"""Check a normalized query map offline. No network, credentials or account changes."""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


def require(ok, message):
    if not ok:
        raise ValueError(message)


def string(value, label):
    require(isinstance(value, str) and value.strip() == value and value, label)
    return value


def sequence(value, label):
    require(isinstance(value, list), label)
    return value


def url(value):
    parsed = urlsplit(string(value, "ожидается непустая ссылка"))
    require(parsed.scheme in ("http", "https") and parsed.hostname and not parsed.username
            and not any(ch.isspace() for ch in value), "нужен полный URL без логина")
    return value


def tokens(value):
    # Keep model codes and decimal points intact. Normalize only the case and spaces.
    value = string(value, "проверьте текст запроса или фразы")
    require(re.fullmatch(r"[\w]+(?:[./-][\w]+)*(?:\s+[\w]+(?:[./-][\w]+)*)*", value),
            "сложный синтаксис, задайте явно нормализованные слова или проверьте вручную")
    return Counter(value.casefold().split())


def phrase(value):
    value = string(value, "нужна строка ключа или минуса")
    quoted = value.startswith('"') and value.endswith('"')
    return tokens(value[1:-1] if quoted else value), quoted


def matches(rule, query):
    words, quoted = rule
    return words == query if quoted else not (words - query)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys()
            and obj.keys() <= set(required) | set(optional),
            "проверьте поля, обязательны " + ", ".join(required) +
            ", дополнительные " + ", ".join(optional))


def audit(data):
    fields(data, ["complete", "groups", "cases"], ["minus"])
    require(type(data["complete"]) is bool, "complete должен быть true или false")
    common = [phrase(v) for v in sequence(data.get("minus", []), "minus должен быть массивом")]
    groups = {}
    for item in sequence(data["groups"], "ожидается массив groups"):
        fields(item, ["id", "active", "keys", "url"], ["minus"])
        group = string(item["id"], "нужен строковый ID группы")
        require(group not in groups, "повтор ID группы " + group)
        require(type(item["active"]) is bool, "active должен быть true или false")
        groups[group] = (
            item["active"], url(item["url"]),
            [phrase(v) for v in sequence(item["keys"], "keys должен быть массивом")],
            [phrase(v) for v in sequence(item.get("minus", []), "minus должен быть массивом")],
        )
    require(groups and sequence(data["cases"], "ожидается массив cases"), "пустая выгрузка")
    result = []
    for case in data["cases"]:
        fields(case, ["query", "expected"], ["url", "observed"])
        expected = case["expected"]
        if expected is not None:
            string(expected, "expected должен быть строкой или null")
            require("url" in case, "нужен ожидаемый URL")
            expected_url = url(case["url"])
        else:
            require("url" not in case, "для исключения не нужен URL")
            expected_url = None
        query = tokens(case["query"])
        hits, blocked, issues, matched = [], [], [], {}
        if not data["complete"]:
            issues.append("incomplete")
        for group, (active, landing, keys, minus) in groups.items():
            if not active:
                continue
            indices = [i for i, key in enumerate(keys, 1) if matches(key, query)]
            if not indices:
                continue
            if any(matches(m, query) for m in common + minus):
                blocked.append(group)
            else:
                hits.append(group)
                matched[group] = indices
        if expected is None:
            if hits:
                issues.append("unwanted")
        else:
            if not hits:
                issues.append("gap")
            elif expected not in hits:
                issues.append("wrong_group")
            if expected in hits and groups[expected][1] != expected_url:
                issues.append("wrong_url")
        if len(hits) > 1:
            issues.append("overlap")
        for visit in sequence(case.get("observed", []), "observed должен быть массивом"):
            fields(visit, ["id", "url"])
            actual = string(visit["id"], "нужен ID фактической группы")
            actual_url = url(visit["url"])
            if expected is None:
                issues.append("observed_unwanted")
            else:
                if actual != expected:
                    issues.append("observed_group")
                if actual_url != expected_url:
                    issues.append("observed_url")
        result.append(dict(query=case["query"], expected=expected, candidates=hits,
                           blocked=blocked, key_positions=matched,
                           observed_count=len(case.get("observed", [])),
                           issues=sorted(set(issues))))
    return dict(complete=data["complete"], groups=len(groups),
                active=sum(row[0] for row in groups.values()), cases=result)


def main():
    try:
        require(len(sys.argv) == 2, "запуск: python3 check_routes.py map.json")
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        report = audit(data)
    except (OSError, ValueError, TypeError) as err:
        print("Проверка прервана. " + str(err), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(any(row["issues"] for row in report["cases"]))


if __name__ == "__main__":
    sys.exit(main())

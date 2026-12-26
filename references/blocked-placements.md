# Живой справочник запрещённых площадок (Поиск + РСЯ)

Сырые файлы для копирования прямо в `Управление показами на площадках → Запрет показов на площадках`:
- **Поиск (поисковые партнёры, 23 домена):** [blocked-search-partners.txt](./blocked-search-partners.txt)
- **РСЯ / мобильные приложения / CTV / DSP (108 площадок):** [blocked-rsya-placements.txt](./blocked-rsya-placements.txt)

## Правило обновления списка
1. При каждом аудите отчётов Директа (`Площадки`, `Расход > 0`, `Отказы > 50%` или подозрительные пакеты `com.*` / DSP / агрегаторы) **сразу дописывать новые мусорные домены и bundle ID** в соответствующий `.txt` файл и в этот `.md`.
2. Синхронно добавлять их в запрещённые площадки **всех** активных кампаний (`Сохранить → Reload → Скриншот`).
3. **Никогда не добавлять `yandex.ru` и `ya.ru`** в список запрещённых площадок Поиска — иначе полностью остановишь показы в основной поисковой выдаче Яндекса.

---

## 1. Поисковые партнёры для Поиска (23 домена)

В ЕПК галочка «Продвижение в поисковой выдаче» включает не только `yandex.ru`, но и сторонних поисковых партнёров и агрегаторов. Отдельного тумблера «выключить партнёров» в интерфейсе нет — единственный способ их убрать: `Управление показами на площадках → Запрет показов на площадках`.

**Подтверждённые сливные (обязательно с первого дня):**
- `go.mail.ru`
- `top10deals.ru`

**Полный copy-paste список (23 домена):**
```text
go.mail.ru
top10deals.ru
nova.rambler.ru
search.rambler.ru
rambler.ru
mail.ru
images.yandex.ru
video.yandex.ru
bing.com
poisk.ru
price.ru
tiu.ru
blizko.ru
pulscen.ru
2gis.ru
zoon.ru
yell.ru
otzovik.com
irecommend.ru
avito.ru
youla.ru
ozon.ru
wildberries.ru
```

---

## 2. Полный блэклист РСЯ / мобильных приложений / игр / CTV / DSP (108 площадок)

Собран по фактическим выгрузкам Директа (включая отчёты `Connected TV`, где под видом Smart TV крутились мобильные Android-игры, шагомеры, PDF-ридеры, `ru.ok.android` и `dsp-betweenx.yandex.ru`).

```text
ai.character.app
and.lihuhu.tilesinhole
androhack.ru
androidtvbox.ru
animal.hospital.escape
app.wordpix.android
at.ner.SolitaireKlondike
ball.sort.color.sorting.puzzle.games
ball.sort.puzzle.color.bubble.games.magic
baza-knig.com
bookish.site
bubble.shooter.exxtreme
bus.sand.fall.jam.loop.traffic.flow
car.line.race
casual.obby.asmr.keyboard.run
closet.match.pair.matching.games
com.agedstudio.board.game.dominoes
com.aim.racing
com.ashita.jewel.bloom.color
com.battle.worldofartillery
com.bigc.numlink.number.match
com.camerasideas.instashot
com.changdu.ereader
com.clipglider.gpmain
com.coloros.phonemanager
com.dvex.movp
com.Elecont.WeatherClock
com.gameoverflow.seaplayground
com.gamesvalley.nap.run
com.gamovation.tileclub
com.goods.sorting.games.triple.match3d.puzzle
com.gurupuzzle.find.go.hidden.objects
com.heartsnet.tidyx.gp
com.hole.black.eat.relax.match3d.puzzle
com.hungrystudio.mahjong
com.hw.knock.away
com.ig.mahjong.jam
com.kayac.ball_run
com.lemongame.klondike.solitaire
com.loomgames.pixelflow
com.maxxt.jazzradio
com.mergegame.frostvalley.ru
com.mobile.myeye.pro
com.mongoosenet.bliss
com.mrhamipro.rushriders
com.multicastgames.butcher
com.nebula.ropesort
com.newleaf.app.android.victor
com.nexters.herowars
com.nvtuan.arrowout.android
com.oakever.arrows
com.oakever.tiletrip
com.onlineeraddioo
com.orangeapps.piratetreasure
com.pixel.art.coloring.color.number
com.playspare.supermarket.store.simulator
com.pop.happy.art.paint.by.number.coloring.game
com.pronetis.ironballride2
com.RastleksGames.TheShootout
com.reefgames.fabletown
com.scavenger.hunt.find.my.cat.hidden.object.free.brainly.game
com.sneig.livedrama
com.SpaghettiHouse.EscapeFromBlogger
com.starplay.spider.fighter.openworld
com.swiftsoft.anixartd
com.teslacoilsw.launcher
com.toplinkc.foxexcellent
com.vincentb.mobcontrol
com.vitastudio.mahjong
com.wood.bolt.wordle.screw.nuts.puzzle
deti-online.com
dsp-betweenx.yandex.ru
federal.tv
game.yandex.ru
games.yandex.ru
images.yandex.ru
inoriginal.net
kidultlovin.word.zen
kz.aybek.ubt
linkdesks.merge.gossipstreet
lord2025film.ru
mail.ru
mail.yandex.ru
muzvox.org
ok.ru
org.aka.messenger
pdf.reader.pdfviewer.pdfeditor
pedometer.stepcounter.calorieburner.pedometerforwalking
pedometer.steptracker.calorieburner.stepcounter
pixelora.flow.pixel.art.snake.puzzle.game
rockfilm.top
ru.ok.android
ru.skillcap.narde
rutube.ru
rutuner.ru
se.maginteractive.quizduel2
shedevrum.ai
spell.word.screw.sort.puzzle
sport-strana.ru
triple.sorting.bubble.fish.match
turk-tv-tops.online
tv.kanali.online.tvigo
tv.kanali.online.tvigotv
video.yandex.ru
vkvideo.ru
webcams365.online
ya-turbo.ru
фонобеседа.рф
```

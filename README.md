# S.T.A.L.K.E.R. Cinema Studio 1.04b — Vanilla Anomaly

**Русский** · [English](#english)

<p align="center">
  <a href="https://www.youtube.com/watch?v=6HtkkE6ZUx4"><img src="images/logo.jpg" alt="S.T.A.L.K.E.R. Cinema Studio" width="100%"></a>
</p>
<p align="center"><a href="https://www.youtube.com/watch?v=6HtkkE6ZUx4"><b>▶ Трейлер на YouTube · Watch the trailer</b></a></p>
<p align="center">
  <img src="images/ui_scene.jpg" alt="Scene layout" width="100%">
</p>
<p align="center">
  <img src="images/ui_npc.jpg" alt="NPC properties" width="49%">
  <img src="images/ui_props.jpg" alt="Directing NPCs" width="49%">
</p>
<p align="center">
  <img src="images/ui_camera_path.jpg" alt="Camera flythrough" width="100%">
</p>
<p align="center"><sub>Интерфейс Киностудии в игре (скриншоты сделаны в G.A.M.M.A.) · Cinema Studio in-game interface (screenshots taken in G.A.M.M.A.)</sub></p>

Киностудия — мод для съемки фильмов прямо в игре: таймлайн с ключами, камеры и пролетки, камеры на костях персонажей и техники, глубина резкости, NPC по командам (бег, укрытия, стрельба, смерти, отряды), бой силами ИИ игры с записью в дубли, техника, погода и время суток по ключам, выбросы, молнии, реквизит, свет и эффекты.

Это версия для **чистой S.T.A.L.K.E.R. Anomaly 1.5.3**. Версия для G.A.M.M.A. — в отдельном репозитории: [cinema-studio-release](https://github.com/TRUESTALKERyt/cinema-studio-release).

Это бета (1.04b).

## Скачать

[Releases → latest](https://github.com/TRUESTALKERyt/cinema-studio-vanilla-release/releases/latest): файл **CinemaStudio-1.04b-Anomaly-Installer.zip**.

## Руководство

**[Руководство по студии](docs/guide_ru.md)**

## Требования

- Windows 10 или 11.
- **S.T.A.L.K.E.R. Anomaly 1.5.3** без сторонних модов поверх. С другими модами работа не проверялась.
- **Modded Exes** — exe игры с оверлеем ImGui, на нем работает интерфейс студии ([themrdemonized/xray-monolith](https://github.com/themrdemonized/xray-monolith)). **Они уже в комплекте**: если их нет, установщик поставит их сам.
- Около 2 ГБ свободного места на диске с Anomaly (студия — около 0,8 ГБ, Modded Exes — около 0,2 ГБ).

### Чем отличается от версии для GAMMA

В версии для Anomaly только файлы самой Anomaly. Реквизит с уровней вырезан заново из ванильных карт. Миниатюры в браузере есть не у всего реквизита.

## Установка

### Установщиком

1. Распакуйте архив.
2. Закройте игру.
3. Запустите **«Установить Киностудию.cmd»** (или **«Install Cinema Studio.cmd»**). Окно установщика на русском и английском, язык переключается флагами справа вверху.
4. Установщик сам найдет папку Anomaly (папку с `bin` и `db`). Если не нашел или нашел не ту, укажите ее кнопкой «Обзор...».
5. Нажмите **«Установить»**.

Что делает установщик:
- проверяет папку Anomaly, место на диске и целостность архивов (SHA256);
- если в Anomaly нет Modded Exes, ставит их из комплекта. Родные exe игры сохраняются в резервную копию и возвращаются при удалении студии. Если Modded Exes уже стоят, установщик их не трогает;
- распаковывает `gamedata` студии в папку Anomaly. Если какой-то файл студии заменяет чужой (например, от другого мода), чужой сохраняется в `Anomaly\cinema_studio_install\backup\<дата>` и возвращается при удалении;
- если студия уже стоит, обновляет ее и убирает файлы прежней версии, которых нет в новой;
- очищает кэш шейдеров студии (`Anomaly\appdata\shaders_cache`), иначе игра возьмет старые.

Список установленных файлов — `Anomaly\cinema_studio_install\files.txt`. Журнал установки — `Anomaly\cinema_studio_installer.log`.

### Вручную

В комплекте два архива. **ModdedExes.zip** (папки `bin` и `gamedata`) — если Modded Exes у вас еще нет, распакуйте его в корень Anomaly (рядом с `bin` и `db`) с заменой. **CinemaStudio-1.04b-Anomaly.zip** (одна папка `gamedata`) — распакуйте туда же с заменой. Если до этого стояла другая версия студии, удалите папку `Anomaly\appdata\shaders_cache`: игра пересоберет шейдеры при запуске.

## Как открыть студию

1. Запустите игру на DX11 и загрузите сохранение.
2. Откройте оверлей: клавиша действия «Редактор» в настройках управления (по умолчанию **F11**; в настройках можно продублировать во второй слот удобную клавишу, у меня стояла **F8**).
3. В меню оверлея выберите **Mods → Cinema Studio**.

Интерфейс студии открывается на русском. Английский включается в верхнем меню: **«Настройки» → English**, выбор запоминается. Английский перевод интерфейса сделан с помощью нейросети и местами может быть неточным.

Если снимаете в отдельном сохранении, в меню «Сцена» есть пункт **«Сделать текущее сохранение «Киностудией»»**. Он прячет массовку, замораживает время и отключает переходы между локациями. Отметка записывается в сохранение навсегда, поэтому сохраняйтесь в отдельный слот.

Сцены хранятся в `Anomaly\appdata\cinema`.

## Основные клавиши

| Клавиша | Действие |
|---|---|
| F3 | Свободная камера |
| WASD, Q / E | Полет, вверх / вниз |
| Нумпад 4 / 6 / 8 / 5 | Поворот камеры |
| Insert / Delete | Объектив (FOV) в свободной камере |
| Ctrl+F10 | Ключ камеры |
| F4 | Окно «Камера» в режиме «Съемка» |
| Пробел | Старт / стоп |
| Ctrl+Shift+F12 | Запись пролетки |
| Ctrl+Z / Ctrl+Y | Отменить / повторить |
| Delete | Удалить выделенное |
| Ctrl+S | Сохранить сцену |
| Ctrl+B | Запечь сцену |
| Shift+F1 | Спрятать панели |

## Совместимость с модами

Киностудия разрабатывается для ванильной S.T.A.L.K.E.R. Anomaly 1.5.3 и затем адаптируется под конкретные готовые сборки (сейчас это G.A.M.M.A.). Вместе с другими модами и аддонами она не проверяется. Если у вас свой набор аддонов, особенно кооп-моды или моды, которые меняют спавн NPC, студия может работать неправильно. Такие случаи мы смотрим, но исправление для любой комбинации модов не обещаем.

## Если что-то сломалось

Лог студии — `Anomaly\appdata\cinema_studio.log`. Он начинается заново при каждом запуске, три прошлых лежат рядом: `cinema_studio.1.log` (предыдущий), `cinema_studio.2.log`, `cinema_studio.3.log`. Если игра вылетела и вы ее перезапустили, лог упавшего запуска — `cinema_studio.1.log`.

Вылеты движка пишутся в `Anomaly\appdata\logs\xray_<имя>.log`.

Присылайте эти файлы вместе с описанием, что делали перед сбоем.

## Удаление

Запустите **«Установить Киностудию.cmd»** и нажмите **«Удалить»**. Файлы студии удаляются по списку установки, чужие файлы возвращаются из резервной копии, кэш шейдеров студии очищается. Если Modded Exes ставил установщик, они тоже удаляются, и возвращаются родные exe игры. Ваши сцены остаются, если не отметить «при удалении стереть и мои сцены».

Если ставили вручную — удалите из `Anomaly\gamedata` файлы студии (их пути есть в архиве `CinemaStudio-1.04b-Anomaly.zip`) и папку `Anomaly\appdata\shaders_cache`.

---

<a name="english"></a>
# English

Cinema Studio is a filmmaking mod for S.T.A.L.K.E.R.: shoot films right inside the game. Keyframe timeline, cameras and flythroughs, cameras attached to character and vehicle bones, depth of field, NPCs driven by commands (running, cover, firing, deaths, squads), battles handed to the game's own AI and recorded into takes, vehicles, weather and time of day on keys, emissions, lightning, props, lights and effects.

This is the version for **clean S.T.A.L.K.E.R. Anomaly 1.5.3**. The G.A.M.M.A. version lives in its own repository: [cinema-studio-release](https://github.com/TRUESTALKERyt/cinema-studio-release).

This is a beta (1.04b).

## Download

[Releases → latest](https://github.com/TRUESTALKERyt/cinema-studio-vanilla-release/releases/latest): **CinemaStudio-1.04b-Anomaly-Installer.zip**.

## User guide

**[Cinema Studio user guide](docs/guide_en.md)** — every menu, button and hotkey with screenshots. The same as one file: [PDF](docs/CinemaStudio_Guide_EN.pdf).

## Requirements

- Windows 10 or 11.
- **S.T.A.L.K.E.R. Anomaly 1.5.3** with no extra mods on top. It has not been tested with other mods.
- **Modded Exes** — the game exes with the ImGui overlay the studio interface runs on ([themrdemonized/xray-monolith](https://github.com/themrdemonized/xray-monolith)). **They come with the package**: if they are missing, the installer puts them in.
- About 2 GB free on the Anomaly drive (the studio is about 0.8 GB, Modded Exes about 0.2 GB).

### How it differs from the GAMMA version

The Anomaly version uses only Anomaly's own files: characters, weapons, mutants, animations and sounds are vanilla. Level props were cut again from the vanilla maps. Not every prop has a thumbnail in the browser.

## Install

### With the installer

1. Unpack the whole package into any folder.
2. Close the game.
3. Run **«Install Cinema Studio.cmd»** (or «Установить Киностудию.cmd» — the same installer). The installer window is in English and Russian; switch with the flags at the top right.
4. The installer finds your Anomaly folder (the one with `bin` and `db`). If it doesn't, pick it with «Browse...».
5. Press **«Install»**.

What the installer does:
- checks the Anomaly folder, free space and the archives (SHA256);
- if Anomaly has no Modded Exes, installs them from the package. The stock game exes are saved to the backup and come back when the studio is removed. If Modded Exes are already there, the installer leaves them as is;
- unpacks the studio `gamedata` into the Anomaly folder. If a studio file replaces someone else's file (another mod, for example), that file is saved to `Anomaly\cinema_studio_install\backup\<date>` and put back on remove;
- if the studio is already installed, updates it and removes the old version's files that the new one no longer has;
- clears the studio shader cache (`Anomaly\appdata\shaders_cache`), otherwise the game keeps the old shaders.

The list of installed files is `Anomaly\cinema_studio_install\files.txt`. Install log: `Anomaly\cinema_studio_installer.log`.

### By hand

The package has two archives. **ModdedExes.zip** (`bin` and `gamedata` folders) — if you don't have Modded Exes yet, unpack it into the Anomaly folder (next to `bin` and `db`) with replace. **CinemaStudio-1.04b-Anomaly.zip** (a single `gamedata` folder) — unpack it there too, with replace. If another studio version was installed before, delete `Anomaly\appdata\shaders_cache`: the game rebuilds the shaders on start.

## Opening the studio

1. Start the game on DX11 and load a save.
2. Open the overlay: the «Editor» action key in the controls settings (**F11** by default).
3. In the overlay menu choose **Mods → Cinema Studio**.

The studio UI starts in Russian. Switch to English in the top menu: **«Настройки» (Settings) → English** — it remembers your choice. The English translation was made with the help of AI and may be inaccurate in places.

To film in a separate save, the «Scene» menu has **«Turn the current save into Cinema Studio»**. It hides the extras, freezes time and disables level transitions. The mark is written into the save for good, so use a separate save slot.

Scenes are stored in `Anomaly\appdata\cinema`.

## Main keys

| Key | Action |
|---|---|
| F3 | Free camera |
| WASD, Q / E | Fly, up / down |
| Numpad 4 / 6 / 8 / 5 | Turn the camera |
| Insert / Delete | Lens (FOV) in the free camera |
| Ctrl+F10 | Camera key |
| F4 | Camera window in Shoot mode |
| Space | Start / stop |
| Ctrl+Shift+F12 | Record a flythrough |
| Ctrl+Z / Ctrl+Y | Undo / redo |
| Delete | Delete the selection |
| Ctrl+S | Save the scene |
| Ctrl+B | Bake the scene |
| Shift+F1 | Hide the panels |

## Compatibility with mods

Cinema Studio is developed for vanilla S.T.A.L.K.E.R. Anomaly 1.5.3 and then adapted to specific ready-made modpacks (right now G.A.M.M.A.). It is not tested together with other mods and addons. With your own set of addons, especially co-op mods or mods that change NPC spawning, the studio may not work correctly. We do look into such cases, but we can't promise a fix for every mod combination.

## If something breaks

The studio log is `Anomaly\appdata\cinema_studio.log`. It starts fresh on every launch; the three previous ones sit next to it: `cinema_studio.1.log` (the last one), `cinema_studio.2.log`, `cinema_studio.3.log`. If the game crashed and you started it again, the crashed run is in `cinema_studio.1.log`.

Engine crashes go to `Anomaly\appdata\logs\xray_<name>.log`.

Send these files together with what you were doing when it broke.

## Uninstall

Run **«Install Cinema Studio.cmd»** and press **«Remove»**. The studio files are removed by the install list, other mods' files come back from the backup, the studio shader cache is cleared. If the installer put in Modded Exes, they are removed too and the stock game exes come back. Your scenes stay unless you tick «also erase my scenes on remove».

If you installed by hand, delete the studio files from `Anomaly\gamedata` (their paths are in `CinemaStudio-1.04b-Anomaly.zip`) and the `Anomaly\appdata\shaders_cache` folder.

---

**Modded Exes** — [themrdemonized/xray-monolith](https://github.com/themrdemonized/xray-monolith), included in the package as is (build of 16.05.2026).

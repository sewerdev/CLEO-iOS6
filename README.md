# CLEO iOS 6 — Sewerdev · 1.0

[English](#english) | [Русский](#русский)

## English

I made this CLEO compatibility layer and in-game overlay for my jailbroken iPad mini running **iOS 6.1.3 and GTA: San Andreas 1.06 (ARMv7)**. I am publishing my current setup as version **1.0**, including the scripts installed on my device.

### Features

- I open the overlay with one continuous swipe **from the very top to the very bottom, down the center of the screen**.
- I keep the built-in cheats in one section, with page navigation that wraps in both directions.
- I can switch the overlay and built-in cheat labels between **Russian and English** in Settings. My choice is saved between launches. Third-party scripts keep their own text and filenames.
- I load compatible `.csi` scripts manually and `.csa` scripts automatically from `/var/mobile/Documents/CS/`. New files are detected automatically; `.fxt` files supply script text.
- I provide on-screen directional buttons, confirmation and exit for supported mobile touch commands. This is a compatibility subset, not a full Android CLEO implementation or a nine-zone touch grid.
- I include a 30/60 FPS option and a link to [my Telegram channel](https://t.me/VestronVulture). The FPS setting does not guarantee a constant 60 FPS on an A5.
- I attach my overlay beside the game's rendering view to avoid triggering framebuffer layout changes when opening menus.

### My bundled scripts

| File | Purpose |
| --- | --- |
| `1_CHEATS_1.csi` + `.fxt` | Original cheat script; recognized and represented by the built-in Cheats section |
| `gtasa_carspawn.csi` + `.fxt` | Vehicle spawner; original title “GTASA by HAF” |
| `menu weapons v2.csi` + `.fxt` | Weapon menu; original title “All Weapons” |
| `Teleport.csi` | Teleport menu |
| `Trans Fender.csi` | Vehicle tuning menu |

I preserve the original scripts and their authorship. My authorship is the iOS compatibility work and overlay, not the third-party scripts. I have not included Mission Selector: native mission creation is still unsupported.

### Installation

1. I use a jailbroken device with Cydia Substrate and GTA SA **1.06, ARMv7**. The build uses fixed addresses for that executable; other versions are unsupported.
2. I fully close GTA SA and back up any existing CLEO files and saves.
3. I copy **both** files from `tweak/` to `/Library/MobileSubstrate/DynamicLibraries/`:
   - `CLEOiOS6.dylib`
   - `CLEOiOS6.plist`
4. I copy the `.csi` and `.fxt` files from `scripts/` to `/var/mobile/Documents/CS/`, creating that folder if necessary. I give `mobile` read access to these files and write access to the CS folder. Standard file permissions are `644`, folders `755`; I do not make everything `777`.
5. I launch GTA SA, load my save, then swipe all the way down the center. In **Settings → Language / Язык** I switch RU/EN.

I can copy these files over USB using AFC2 and a file manager. I do not need SSH or a game IPA from this repository. For removal, I close the game and remove the two tweak files; I can keep my script folder.

### Limits of 1.0

I tested this setup on an iPad mini 1 with iOS 6.1.3 and GTA SA 1.06. I do not claim support for every mobile CLEO opcode, every device, or newer game builds. The Import button currently refreshes script discovery; it is not a system file picker. I install additional scripts by copying them to CS. Native thread/mission creation is rejected. I keep third-party script languages unchanged when switching the overlay language.

The release does not include GTA executables, game assets, saves, device identifiers, or a full SilentPatch port. Existing modifications to my game executable are not distributed here; the settings toggle patches the supported in-memory FPS cap.

### Screenshots from my iPad

![My CLEO menu](docs/images/menu.png)
![My built-in cheats](docs/images/cheats.png)
![English interface](docs/images/settings-en.png)

### Build

I use Python 3, LLVM 17 (`clang` and `ld.lld` on PATH), Keystone and Capstone:

```sh
python -m pip install -r requirements.txt
python build.py
```

The result is `tweak/CLEOiOS6.dylib`. I build from the repository root. The build checks that the linked runtime contains no unresolved ELF relocation sections. This is a custom ARMv7 Mach-O builder, not a standard Theos project.

## Русский

Я сделал этот слой совместимости CLEO и игровое меню для своего iPad mini с джейлбрейком, **iOS 6.1.3 и GTA: San Andreas 1.06 (ARMv7)**. Выкладываю свою текущую сборку как **1.0**, вместе со скриптами, которые стоят у меня.

### Возможности

- Я открываю меню одним непрерывным свайпом **от самого верха до самого низа экрана по центру**.
- Встроенные читы собраны в одном разделе. Страницы листаются в обе стороны по кругу.
- В настройках я переключаю меню и названия встроенных читов между **русским и английским**. Выбор сохраняется после перезапуска. Текст и имена сторонних скриптов остаются авторскими.
- Совместимые `.csi` я запускаю вручную, `.csa` запускаются автоматически. Папка — `/var/mobile/Documents/CS/`. Новые файлы подхватываются автоматически, текст скриптов берётся из `.fxt`.
- Для поддерживаемых мобильных команд есть экранные стрелки, выбор и выход. Это часть совместимости с мобильным CLEO; сетку из девяти сенсорных областей я не добавлял.
- В настройках есть 30/60 FPS и [мой Telegram-канал](https://t.me/VestronVulture). Постоянные 60 FPS на A5 я не обещаю.
- Меню находится рядом с игровым представлением, чтобы его открытие не вызывало пересоздание игрового кадрового буфера.

### Скрипты в комплекте

| Файл | Назначение |
| --- | --- |
| `1_CHEATS_1.csi` + `.fxt` | Исходный чит-скрипт; распознаётся и представлен встроенным разделом «Читы» |
| `gtasa_carspawn.csi` + `.fxt` | Спавнер машин, авторское название «GTASA by HAF» |
| `menu weapons v2.csi` + `.fxt` | Меню оружия, авторское название «All Weapons» |
| `Teleport.csi` | Меню телепортации |
| `Trans Fender.csi` | Меню тюнинга |

Я сохраняю исходные скрипты и авторство. Моя работа — совместимость с iOS и оверлей, а не авторство сторонних скриптов. Mission Selector я не включал: запуск нативных миссий пока не поддерживается.

### Установка

1. Я использую устройство с джейлбрейком, Cydia Substrate и GTA SA **1.06, ARMv7**. В сборке фиксированные адреса этого исполняемого файла; другие версии не поддерживаются.
2. Я полностью закрываю GTA SA и сохраняю копии старых файлов CLEO и сохранений.
3. Я копирую **оба** файла из `tweak/` в `/Library/MobileSubstrate/DynamicLibraries/`: `CLEOiOS6.dylib` и `CLEOiOS6.plist`.
4. Файлы `.csi` и `.fxt` из `scripts/` я кладу в `/var/mobile/Documents/CS/`. Если папки нет — создаю её. Пользователю `mobile` нужен доступ на чтение файлов и запись в папку CS. Обычные права: файлы `644`, папки `755`.
5. Я запускаю игру, загружаю сохранение и делаю полный свайп сверху вниз по центру. В **Настройки → Language / Язык** переключаю RU/EN.

Я могу скопировать файлы по USB через AFC2 и файловый менеджер; SSH не обязателен. Для удаления закрываю игру и удаляю два файла твика. Папку со скриптами можно оставить.

### Ограничения 1.0

Я проверял сборку на iPad mini 1 с iOS 6.1.3 и GTA SA 1.06. Совместимость со всеми командами Android CLEO, устройствами и версиями игры я не заявляю. Кнопка «Импорт» сейчас обновляет список скриптов, а не открывает системный выбор файлов. Новые скрипты я добавляю копированием в CS. Создание нативных потоков и миссий отклоняется. Переключение языка меню не переводит сторонние скрипты.

В релизе нет исполняемых файлов GTA, игровых ресурсов, сохранений, идентификаторов устройства и полного порта SilentPatch. Мои отдельные изменения исполняемого файла игры сюда не входят; переключатель в настройках меняет поддерживаемый лимит FPS в памяти игры.

### Сборка

Я использую Python 3, LLVM 17 (`clang` и `ld.lld` в PATH), Keystone и Capstone:

```sh
python -m pip install -r requirements.txt
python build.py
```

Результат — `tweak/CLEOiOS6.dylib`. Сборку запускаю из корня репозитория. Сборщик проверяет отсутствие неподдерживаемых ELF-релокаций. Это собственный сборщик ARMv7 Mach-O, а не проект Theos.

## Credits / Авторы

I publish my iOS adaptation as **Sewerdev** / Свою адаптацию для iOS я публикую как **Sewerdev**.

- Original cheat script: **Slogon111** (`1_CHEATS_1`).
- Vehicle spawner: **HAF**, as credited by its supplied text.
- The other bundled scripts retain their original binaries and embedded credits; I do not assign unknown authors or claim them as my own.
- Opcode metadata: [Sanny Builder Library](https://github.com/sannybuilder/library), `sa_mobile` definitions. I use this data for command validation.
- Hooking dependency: Cydia Substrate / `MSHookFunction`; not bundled.
- GTA: San Andreas belongs to Rockstar Games. This is an unofficial modification.

See [THIRD_PARTY.md](THIRD_PARTY.md) for the scope of licensing and bundled files.

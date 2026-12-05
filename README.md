# CLEO iOS 6 | Sewerdev | 1.0

[English](#english) | [Русский](#русский)

## English

CLEO for GTA: San Andreas **1.06 on jailbroken iOS 6**. Built for my iPad mini, with an in-game menu and the scripts from my setup.

[Download 1.0](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.0)

### Features

- Open the menu by swiping **from the top edge to the bottom edge, down the center of the screen**.
- Built-in cheats in one section. Pages wrap in both directions.
- Russian and English menu text. Change the language in Settings; the choice stays after restarting. Third-party scripts keep their own text.
- Automatic detection of new scripts in `/var/mobile/Documents/CS/`. Launch `.csi` files from the menu; `.csa` files start automatically. Keep matching `.fxt` files alongside them.
- On-screen arrows, confirm and exit buttons for supported mobile script controls.
- A 30/60 FPS setting. Constant 60 FPS on an A5 is not guaranteed.
- [Telegram: @VestronVulture](https://t.me/VestronVulture).

### Included scripts

| File | What it does |
| --- | --- |
| `1_CHEATS_1.csi` + `.fxt` | Original cheat script, shown through the built-in Cheats section |
| `gtasa_carspawn.csi` + `.fxt` | Vehicle spawner, GTASA by HAF |
| `menu weapons v2.csi` + `.fxt` | Weapon menu, All Weapons |
| `Teleport.csi` | Teleport menu |
| `Trans Fender.csi` | Vehicle tuning |

The scripts keep their original files and credits. My work is the iOS support and overlay. Mission Selector is not included because native mission launching is not supported yet.

### Installation

Requires **GTA SA 1.06, ARMv7, a jailbreak and Cydia Substrate**. The build uses addresses from this game version. Other versions are unsupported.

1. Fully close GTA SA. Back up your saves and any existing CLEO files.
2. Copy `CLEOiOS6.dylib` and `CLEOiOS6.plist` from `tweak/` to `/Library/MobileSubstrate/DynamicLibraries/`.
3. Copy the `.csi` and `.fxt` files from `scripts/` to `/var/mobile/Documents/CS/`. Create the folder if needed.
4. Make sure `mobile` can read the files and write to the CS folder. Usual permissions: `644` for files, `755` for folders.
5. Start the game, load a save and swipe down the center from edge to edge. The language switch is in **Settings → Language / Язык**.

Files can be copied over USB with AFC2 and a file manager. SSH is optional. To uninstall, close the game and remove the two files from DynamicLibraries. The scripts can stay in CS.

### What to expect from 1.0

Tested on **iPad mini 1, iOS 6.1.3, GTA SA 1.06**. This build supports some mobile CLEO commands, not every Android script. There is no nine-zone touch grid. Native thread and mission creation are blocked.

The Import button refreshes the script list. To add a script, copy it into CS; there is no file picker yet. Changing the menu language does not translate third-party scripts.

The overlay sits beside the game's rendering view so opening it does not trigger framebuffer layout changes.

Game files, saves and a full SilentPatch port are not included. Separate edits to my game executable are not part of this release. The FPS toggle changes the supported frame cap in memory.

### Screenshots

Taken on my iPad.

![CLEO menu](docs/images/menu.png)
![Built-in cheats](docs/images/cheats.png)
![English settings](docs/images/settings-en.png)

### Build

Requirements: Python 3, LLVM 17 with `clang` and `ld.lld` on PATH, Keystone and Capstone.

Run from the repository root:

```sh
python -m pip install -r requirements.txt
python build.py
```

Output: `tweak/CLEOiOS6.dylib`. The build checks for unsupported ELF relocations. It uses a custom ARMv7 Mach-O builder.

## Русский

CLEO для GTA: San Andreas **1.06 на iOS 6 с джейлбрейком**. Сборка для моего iPad mini: игровое меню и скрипты, которые стоят у меня.

[Скачать 1.0](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.0)

### Возможности

- Открытие меню по свайпу **от верхнего края до нижнего по центру экрана**.
- Встроенные читы в одном разделе. Страницы листаются в обе стороны по кругу.
- Русский и английский язык меню. Переключение в настройках, выбор сохраняется после перезапуска. У сторонних скриптов остаётся свой текст.
- Автоматический поиск новых скриптов в `/var/mobile/Documents/CS/`. Файлы `.csi` запускаются через меню, `.csa` запускаются сами. Файлы `.fxt` нужно класть рядом со скриптами.
- Экранные стрелки, выбор и выход для поддерживаемых команд мобильных скриптов.
- Переключатель 30/60 FPS. Постоянные 60 кадров на A5 не гарантируются.
- [Telegram: @VestronVulture](https://t.me/VestronVulture).

### Скрипты в комплекте

| Файл | Для чего |
| --- | --- |
| `1_CHEATS_1.csi` + `.fxt` | Исходный чит-скрипт, представлен встроенным разделом Читы |
| `gtasa_carspawn.csi` + `.fxt` | Спавнер машин, GTASA by HAF |
| `menu weapons v2.csi` + `.fxt` | Меню оружия, All Weapons |
| `Teleport.csi` | Телепорт |
| `Trans Fender.csi` | Тюнинг машин |

Скрипты сохранены в исходном виде, с авторскими именами и подписями. Моя работа здесь: поддержка iOS и оверлей. Mission Selector пока не включён, запуск нативных миссий ещё не поддерживается.

### Установка

Нужны **GTA SA 1.06, ARMv7, джейлбрейк и Cydia Substrate**. В сборке используются адреса этой версии игры. Другие версии не поддерживаются.

1. Полностью закрой игру. Сохрани копии сохранений и старых файлов CLEO.
2. Скопируй `CLEOiOS6.dylib` и `CLEOiOS6.plist` из `tweak/` в `/Library/MobileSubstrate/DynamicLibraries/`.
3. Файлы `.csi` и `.fxt` из `scripts/` положи в `/var/mobile/Documents/CS/`. Если папки нет, создай её.
4. Пользователю `mobile` нужен доступ на чтение файлов и запись в папку CS. Обычные права: `644` для файлов, `755` для папок.
5. Запусти игру, загрузи сохранение и проведи пальцем сверху вниз по центру, от края до края. Язык меняется в **Настройки → Language / Язык**.

Файлы можно перекинуть по USB через AFC2 и файловый менеджер. SSH не обязателен. Для удаления закрой игру и удали два файла из DynamicLibraries. Скрипты в CS можно оставить.

### Что работает в 1.0

Сборка проверена на **iPad mini 1, iOS 6.1.3 и GTA SA 1.06**. Поддерживается часть команд мобильного CLEO, поэтому не каждый Android-скрипт запустится. Сетки из девяти сенсорных областей нет. Создание нативных потоков и миссий заблокировано.

Кнопка Импорт обновляет список скриптов. Новые файлы нужно копировать в CS, выбора файлов через меню пока нет. Смена языка меню не переводит сторонние скрипты.

Оверлей расположен рядом с игровым представлением, чтобы открытие меню не вызывало пересоздание кадрового буфера.

Игровых файлов, сохранений и полного порта SilentPatch в комплекте нет. Отдельные изменения моего исполняемого файла игры сюда не входят. Переключатель FPS меняет поддерживаемый лимит кадров в памяти.

### Скриншоты

Сняты на моём iPad. Посмотреть можно выше, в английском разделе.

### Сборка

Нужны Python 3, LLVM 17 с `clang` и `ld.lld` в PATH, Keystone и Capstone.

Запуск из корня репозитория:

```sh
python -m pip install -r requirements.txt
python build.py
```

Готовый файл: `tweak/CLEOiOS6.dylib`. Сборщик проверяет отсутствие неподдерживаемых ELF-релокаций. Для ARMv7 Mach-O используется собственный сборщик.

## Credits / Авторы

iOS support and overlay / Поддержка iOS и оверлей: **Sewerdev**.

- Original cheat script / Исходный чит-скрипт: **Slogon111** (`1_CHEATS_1`).
- Vehicle spawner / Спавнер машин: **HAF**, as credited in its text / указан в тексте скрипта.
- Other scripts retain their embedded credits. Unknown authors are not attributed to Sewerdev. / У остальных скриптов сохранены авторские подписи. Скрипты с неизвестным автором не приписываются Sewerdev.
- Command definitions / Описания команд: [Sanny Builder Library](https://github.com/sannybuilder/library), `sa_mobile`.
- Hooking / Перехват функций: Cydia Substrate, `MSHookFunction`. Substrate is not bundled / Substrate в комплект не входит.
- GTA: San Andreas belongs to Rockstar Games. This is an unofficial mod. / GTA: San Andreas принадлежит Rockstar Games. Это неофициальный мод.

Licensing details / Подробности о лицензиях: [THIRD_PARTY.md](THIRD_PARTY.md).

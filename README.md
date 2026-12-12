# CLEO iOS 6 | Sewerdev | 1.1

[English](#english) | [Русский](#русский)

## English

CLEO for **32-bit ARMv7 devices running jailbroken iOS 6 and GTA: San Andreas 1.16**. An in-game menu and the scripts from my setup. Tested on iPad mini 1; other 32-bit devices have not been tested yet.

[Download 1.1](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.1)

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

### Install a DEB

Choose one package from [release 1.1](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.1):

| Package | Contents |
| --- | --- |
| [CLEO-iOS6-1.1-core.deb](https://github.com/sewerdev/CLEO-iOS6/releases/download/1.1/CLEO-iOS6-1.1-core.deb) | CLEO only, no scripts |
| [CLEO-iOS6-1.1-with-scripts.deb](https://github.com/sewerdev/CLEO-iOS6/releases/download/1.1/CLEO-iOS6-1.1-with-scripts.deb) | CLEO and all five scripts listed below |

Both packages use the same package ID, so install **one**, not both. Cydia Substrate must already be installed. Close GTA SA and back up your scripts and saves first. Open the downloaded DEB in iFile and choose Installer, or install it as root with `dpkg -i /path/to/package.deb`. Then reopen GTA SA. The package puts the tweak and optional scripts in the right folders.

Bundled scripts are marked as configuration files to preserve local edits during upgrades. Removing the tweak normally keeps those files; a purge removes them. Imported scripts and saves are not part of the package.

### Manual installation

Requires **GTA SA 1.16, ARMv7, a jailbreak and Cydia Substrate**. The build uses addresses from this game version. Other versions are unsupported.

1. Fully close GTA SA. Back up your saves and any existing CLEO files.
2. Copy `CLEOiOS6.dylib` and `CLEOiOS6.plist` from `tweak/` to `/Library/MobileSubstrate/DynamicLibraries/`.
3. Copy the `.csi` and `.fxt` files from `scripts/` to `/var/mobile/Documents/CS/`. Create the folder if needed.
4. Make sure `mobile` can read the files and write to the CS folder. Usual permissions: `644` for files, `755` for folders.
5. Start the game, load a save and swipe down the center from edge to edge. The language switch is in **Settings → Language / Язык**.

Files can be copied over USB with AFC2 and a file manager. SSH is optional. To uninstall, close the game and remove the two files from DynamicLibraries. The scripts can stay in CS.

### What to expect from 1.1

Tested on **iPad mini 1, iOS 6.1.3, GTA SA 1.16**. This build supports some mobile CLEO commands, not every Android script. There is no nine-zone touch grid. Native thread and mission creation are blocked.

The Import button refreshes the script list. To add a script, copy it into CS; there is no file picker yet. Changing the menu language does not translate third-party scripts.

The overlay sits beside the game's rendering view so opening it does not trigger framebuffer layout changes.

Game files, saves and a full SilentPatch port are not included. The optional startup repair tool edits only the load commands in a supported game executable. The FPS toggle changes the supported frame cap in memory.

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

To build both DEB variants from the current tweak, run `python build_deb.py`. Packages appear in `packages/`. The DEB builder uses only Python standard-library modules and gzip for old dpkg versions.

Output: `tweak/CLEOiOS6.dylib`. The build checks for unsupported ELF relocations. It uses a custom ARMv7 Mach-O builder.

### Changes in 1.1

- The swipe can run alongside the game's gesture recognizers without delaying game touches.
- It opens the menu when the finger reaches the lower edge band, without waiting for touch-up. Slight hand drift is allowed. Short, upward and off-center swipes are rejected.
- Script controls no longer block opening the main CLEO menu.
- Repeated open/close checks kept the game view's bounds, frame and transform unchanged. The updated swipe was confirmed working on my iPad mini 1.

### If the menu still does not open

First fully close GTA and launch it from its icon. Substrate must load the installed tweak. A direct debugserver launch can skip it; Windows users can run `python tools/launch_usb_windows.py` for that case. This debug launcher needs Apple Mobile Device Support, AFC2 and an already mounted developer disk image matching iOS.

On my custom iOS setup, normal launches also skipped Substrate injection. I fixed that copy of GTA by adding a weak dependency on the installed CLEO library. The optional `python tools/fix_startup_windows.py` applies the same repair over AFC2 without a developer image. Close GTA first and install the DEB before running it. The tool checks the supported ARMv7 executable layout, saves the original executable in `cleo-startup-backups/`, and verifies the write. It changes the game's Mach-O header. Keep the backup for rollback. To undo, close GTA and copy that backup over the game executable at the path printed by the tool. Saves and graphics settings are untouched. This repair is separate from the DEB installer and does not fix Substrate system-wide.

## Русский

CLEO для **32-битных устройств ARMv7 с iOS 6, джейлбрейком и GTA: San Andreas 1.16**. Игровое меню и скрипты из моей сборки. Проверено на iPad mini 1, остальные 32-битные устройства пока не проверялись.

[Скачать 1.1](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.1)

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

### Установка через DEB

Выбери один пакет из [релиза 1.1](https://github.com/sewerdev/CLEO-iOS6/releases/tag/1.1):

| Пакет | Что внутри |
| --- | --- |
| [CLEO-iOS6-1.1-core.deb](https://github.com/sewerdev/CLEO-iOS6/releases/download/1.1/CLEO-iOS6-1.1-core.deb) | Только CLEO, без скриптов |
| [CLEO-iOS6-1.1-with-scripts.deb](https://github.com/sewerdev/CLEO-iOS6/releases/download/1.1/CLEO-iOS6-1.1-with-scripts.deb) | CLEO и все пять скриптов из списка ниже |

Это две версии одного пакета, ставить нужно **одну**. Cydia Substrate уже должен быть установлен. Перед установкой закрой GTA SA и сделай копию скриптов и сохранений. Открой скачанный DEB в iFile и нажми Installer. Другой вариант: установка от root командой `dpkg -i /путь/к/пакету.deb`. Потом заново открой игру. Твик и скрипты попадут в нужные папки автоматически.

Скрипты из комплекта отмечены как файлы настроек, чтобы сохранять локальные правки при обновлении. При обычном удалении твика они остаются, при полном удалении через purge удаляются. Импортированные скрипты и сохранения в пакет не входят.

### Установка вручную

Нужны **GTA SA 1.16, ARMv7, джейлбрейк и Cydia Substrate**. В сборке используются адреса этой версии игры. Другие версии не поддерживаются.

1. Полностью закрой игру. Сохрани копии сохранений и старых файлов CLEO.
2. Скопируй `CLEOiOS6.dylib` и `CLEOiOS6.plist` из `tweak/` в `/Library/MobileSubstrate/DynamicLibraries/`.
3. Файлы `.csi` и `.fxt` из `scripts/` положи в `/var/mobile/Documents/CS/`. Если папки нет, создай её.
4. Пользователю `mobile` нужен доступ на чтение файлов и запись в папку CS. Обычные права: `644` для файлов, `755` для папок.
5. Запусти игру, загрузи сохранение и проведи пальцем сверху вниз по центру, от края до края. Язык меняется в **Настройки → Language / Язык**.

Файлы можно перекинуть по USB через AFC2 и файловый менеджер. SSH не обязателен. Для удаления закрой игру и удали два файла из DynamicLibraries. Скрипты в CS можно оставить.

### Что изменилось в 1.1

- Свайп работает одновременно с игровыми жестами и не задерживает касания в игре.
- Меню открывается, когда палец дошёл до нижнего края. Отпускания ждать не нужно. Небольшое отклонение руки допускается, короткие, обратные и боковые свайпы отсеиваются.
- Управление запущенным скриптом больше не блокирует открытие главного меню CLEO.
- После нескольких открытий и закрытий размеры, положение и поворот игрового представления остались прежними. Работа обновлённого свайпа подтверждена на моём iPad mini 1.

### Если меню не открывается

Полностью закрой GTA и запусти её с иконки. Установленный твик должен загрузить Substrate. При прямом запуске через debugserver он может пропускаться. Для такого случая на Windows есть `python tools/launch_usb_windows.py`. Нужны Apple Mobile Device Support, AFC2 и уже подключённый образ разработчика под свою iOS.

На моей нестандартной сборке iOS Substrate пропускался и при обычном запуске. Для этой копии GTA я добавил слабую зависимость от установленной библиотеки CLEO. Необязательная утилита `python tools/fix_startup_windows.py` делает то же по AFC2, без образа разработчика. Сначала установи DEB и полностью закрой GTA. Утилита проверяет расположение кода поддерживаемой ARMv7-сборки, сохраняет исходный исполняемый файл в `cleo-startup-backups/` и проверяет результат записи. Она меняет заголовок Mach-O игры. Сохрани резервную копию для отката. Для отката закрой GTA и скопируй резервную копию поверх исполняемого файла игры по пути, который напечатала утилита. Сохранения и настройки графики не меняются. Этот фикс запуска применяется отдельно от DEB и не чинит Substrate во всей системе.

### Что работает в 1.1

Сборка проверена на **iPad mini 1, iOS 6.1.3 и GTA SA 1.16**. Поддерживается часть команд мобильного CLEO, поэтому не каждый Android-скрипт запустится. Сетки из девяти сенсорных областей нет. Создание нативных потоков и миссий заблокировано.

Кнопка Импорт обновляет список скриптов. Новые файлы нужно копировать в CS, выбора файлов через меню пока нет. Смена языка меню не переводит сторонние скрипты.

Оверлей расположен рядом с игровым представлением, чтобы открытие меню не вызывало пересоздание кадрового буфера.

Игровых файлов, сохранений и полного порта SilentPatch в комплекте нет. Необязательная утилита исправления запуска меняет только команды загрузки в поддерживаемом исполняемом файле игры. Переключатель FPS меняет поддерживаемый лимит кадров в памяти.

### Скриншоты

Сняты на моём iPad. Посмотреть можно выше, в английском разделе.

### Сборка

Нужны Python 3, LLVM 17 с `clang` и `ld.lld` в PATH, Keystone и Capstone.

Запуск из корня репозитория:

```sh
python -m pip install -r requirements.txt
python build.py
```

Два DEB-пакета из готового твика собираются командой `python build_deb.py`. Результат появится в `packages/`. Для упаковки достаточно стандартной библиотеки Python. Внутри используется gzip для старых версий dpkg.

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

# Русификация Changan Qiyuan Q05 LU+

Русский интерфейс для центрального экрана и приборки Changan Qiyuan Q05 B216. В проекте собраны отдельные Android-модули, инструменты для нативной приборки, навигация на панели водителя и голосовые функции.

Особенность проекта — собственные русские записи четырёх фраз внешнего громкоговорителя во время зарядки, а также переводы и экраны, подготовленные именно для Q05.

## Windows-установщик

[Скачать установщик и прочитать инструкцию](docs/windows-installer.md) — диагностика, получение root и установка русификации для поддерживаемых B216. Полный сценарий русификации на SWC.1460 ещё не подтверждён.

## С чего начать

1. Найдите нужную функцию в таблице и откройте её инструкцию.
2. Проверьте требования к автомобилю и установленным программам.
3. Для большинства Android-модулей нужны B216 и LSPosed. Для предупреждений камер используется Magisk, а обновление ресурсов приборки устанавливается через Q05 Сервис.
4. Перед включением русского интерфейса отключите в LSPosed другие русификаторы для тех же приложений. Для каждого приложения оставляйте включённым только один переводчик.

## Модули

| Модуль | Что делает | Скачать или установить |
| --- | --- | --- |
| [Q05 Русский интерфейс](docs/modules/russian-ui.md) | Переводит меню, настройки автомобиля, виджеты и подсказки на центральном экране. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-ru-3.99.95/qiyuan-q05-russian-ui-3.99.95.apk) |
| [Навигация на приборке](docs/modules/cluster-navigation.md) | Выводит карту Яндекс Навигатора на приборку по свайпу тремя пальцами. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/yandex-cluster-0.98/q05-navigation-0.98.apk)<br>[Установщик Windows](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/yandex-cluster-0.95-test/Qiyuan-Q05-B216-Cluster-Navigation.zip) |
| [Масштаб приложений](docs/modules/app-scale.md) | Меняет размер выбранных приложений; совместимый вариант выбирается по версии LSPosed. | [Установить через Q05 Сервис](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-2.0.92/q05-service-2.0.92.apk) |
| [Интерфейс и настройки](docs/modules/interface-tweaks.md) | Добавляет виджеты кресел, настройки нижней панели, разделение экрана и автозагрузку приложений. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-tweaks-0.1.286/q05-interface-0.1.286.apk) |
| [Рабочая область EzMod](docs/modules/app-workspace.md) | Подгоняет окно EzMod, чтобы нижняя панель не закрывала элементы управления. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-workspace-code7/qiyuan-q05-app-workspace-code7.apk) |
| [Русская озвучка Алисы](docs/modules/russian-voice.md) | Озвучивает по-русски поддерживаемые фразы штатной системы TSpeech. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/alice-voice-code17/q05-alice-voice-code17.apk) |
| [Q05 Голосовой помощник](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-giga-asr-0.41-q05-app-label) | Распознаёт русскую речь и выполняет поддерживаемые команды автомобиля. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-giga-asr-0.41-q05-app-label/q05-giga-asr-0.41-q05-app-label.apk) |
| [Предупреждения камер 360°](docs/modules/avm-magisk.md) | Переводит предупреждение системы кругового обзора. | [Описание и ZIP-файлы](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/magisk-avm-1.3) |
| [Русский интерфейс приборки](docs/modules/native-cluster.md) | Переводит подписи нативной Linux-приборки. | [Обновить через Q05 Сервис](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-2.0.92/q05-service-2.0.92.apk) |
| [Q05 Сервис](docs/modules/q05-service.md) | Устанавливает и настраивает модули и приложения, ищет стабильные обновления в GitHub Releases. | [Скачать APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-2.0.92/q05-service-2.0.92.apk) |

## Q05 Сервис

В простом режиме выберите задачу на главной. В расширенном откройте таблицу модулей, чтобы проверить версии и применить обновления. Переключатель режимов находится вверху экрана.

| Простой режим | Расширенный режим |
| --- | --- |
| [![Главная в светлой теме](screenshots/q05-service/01-home-light.png)](screenshots/q05-service/01-home-light.png) | [![Модули в тёмной теме](screenshots/q05-service/04-modules-dark.png)](screenshots/q05-service/04-modules-dark.png) |

[Оба режима в светлой и тёмной темах](screenshots/q05-service/README.md) · [Как установить и обновить](docs/modules/q05-service.md) · [Что изменилось](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-service-2.0.66)

## Примеры проекта

[Галерея русского интерфейса](screenshots/russian-ui/README.md) · [Приборка до и после перевода](docs/modules/native-cluster.md#скриншоты-до-и-после)

![Настройки автомобиля, раздел «Вождение»](screenshots/russian-ui/01-driving.png)

[Четыре русские реплики внешнего громкоговорителя при зарядке](docs/modules/exterior-charge-voice.md)

## Таблицы перевода

В папке [translations](translations/) лежат русские строки для приложений автомобиля. Название файла соответствует Android-пакету приложения.

Если нашли ошибку, [создайте Issue](https://github.com/LuckDMST/qiyuan-q05-mods/issues). Укажите модель автомобиля, модуль, экран и текст ошибки. Перед отправкой снимка скройте VIN, номера, имена, контакты и данные аккаунтов.

## Благодарности

- [Павлу](https://gitverse.ru/PavelAravin/q05ru) — за помощь с получением root-доступа к головному устройству.
- Автору проекта [changan-a06-ru-assistant](https://github.com/voronoff2803/changan-a06-ru-assistant) — за работу над голосовым помощником. Этот проект я изучал при разработке решения.
- Активным участникам обсуждения на [форуме 4PDA](https://4pda.to/forum/index.php?showtopic=1123480) — за обмен опытом по теме проекта.


# Русификация Changan Qiyuan Q05 LU+

Русский интерфейс для центрального экрана и приборки Changan Qiyuan Q05 B216. В проекте собраны отдельные Android-модули, инструменты для нативной приборки, навигация на панели водителя и голосовые функции.

Особенность проекта — собственные русские записи четырёх фраз внешнего громкоговорителя во время зарядки, а также переводы и экраны, подготовленные именно для Q05.

## Windows-установщик

[Скачать установщик и прочитать инструкцию](docs/windows-installer.md) — диагностика, получение root и установка русификации для поддерживаемых B216. Для SWC.1460 начните с диагностики. Полная установка на этой прошивке пока не гарантирована.

## С чего начать

1. Найдите нужную функцию в одном из двух списков и откройте её инструкцию.
2. Проверьте требования к автомобилю и установленным программам.
3. Устанавливайте модули на стоянке в режиме P. Для большинства модулей Android нужен LSPosed, для системных ZIP-модулей — Magisk.
4. Перед включением русского интерфейса отключите в LSPosed другие русификаторы для тех же приложений. Для каждого приложения оставляйте включённым только один переводчик.

## Мои разработки

[Мой профиль на GitHub](https://github.com/LuckDMST) · [Написать в Telegram](https://t.me/Luck_DMST)

| Модуль и инструкция | Автор | Что делает | Установка |
| --- | --- | --- | --- |
| [Q05 Сервис](docs/modules/q05-service.md) | [LuckDMST](https://t.me/Luck_DMST) | Установка и обновление модулей | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-2.0.92/q05-service-2.0.92.apk) |
| [Русский интерфейс](docs/modules/russian-ui.md) | [LuckDMST](https://t.me/Luck_DMST) | Перевод меню, климата и настроек автомобиля | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-ru-3.99.95/qiyuan-q05-russian-ui-3.99.95.apk) |
| [Интерфейс и настройки](docs/modules/interface-tweaks.md) | [LuckDMST](https://t.me/Luck_DMST) | Нижняя панель, виджеты кресел и разделение экрана | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-tweaks-0.1.286/q05-interface-0.1.286.apk) |
| [Масштаб приложений](docs/modules/app-scale.md) | [LuckDMST](https://t.me/Luck_DMST) и [Игорь](https://t.me/IgorSpisivtsev) | Размер текста, кнопок и карт. Нужен LSPosed API 102 | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-app-scale-1.0.18/q05-app-scale-1.0.18-api102.apk) |
| [Рабочая область EzMod](docs/modules/app-workspace.md) | [LuckDMST](https://t.me/Luck_DMST) | Кнопки EzMod над нижней панелью | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-workspace-0.4.6/q05-appworkspace-0.4.6.apk) |
| [Русская озвучка Алисы](docs/modules/russian-voice.md) | [LuckDMST](https://t.me/Luck_DMST) | Русские ответы штатного помощника в салоне | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/alice-voice-code25/alice-voice-0.25.apk) |
| [Камеры 360°](docs/modules/avm-magisk.md) | [LuckDMST](https://t.me/Luck_DMST) | Перевод предупреждения об открытом багажнике | [Через Сервис](docs/modules/avm-magisk.md) |
| [Перевод приборки](docs/modules/native-cluster.md) | [LuckDMST](https://t.me/Luck_DMST) | Русские подписи и сообщения на приборке B216 с SWC.1371 | [Через Сервис](docs/modules/native-cluster.md) |
| [Озвучка зарядки](docs/modules/exterior-charge-voice.md) | [LuckDMST](https://t.me/Luck_DMST) | Четыре фразы внешнего громкоговорителя | [Через Сервис](docs/modules/exterior-charge-voice.md) |

## Сторонние модули

| Модуль и инструкция | Автор | Что делает | Установка |
| --- | --- | --- | --- |
| [Мост приборки](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/cluster-bridge-0.9.22) | [Игорь](https://t.me/IgorSpisivtsev) | Навигация на приборке | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-bridge-0.9.22/cluster-bridge-vector-0.9.22.apk) |
| [Перевод приборки (Magisk)](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/b216-cluster-ui-0.6.0) | [Игорь](https://t.me/IgorSpisivtsev) | Русские подписи на приборке, включая SDA OS-N 1.2.2 | [ZIP](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/b216-cluster-ui-0.6.0/b216-cluster-ui-0.6.0.zip) |
| [DHU Apps Mods Vector](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/dhu-apps-mods-1.51) | [Игорь](https://t.me/IgorSpisivtsev) | Настройка интерфейса приложений и масштаба карты | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/dhu-apps-mods-1.51/dhu-apps-mods-vector-1.51.apk) |
| [DHU Q05 Integration](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/dhu-q05-integration-1.8) | [Игорь](https://t.me/IgorSpisivtsev) | Навигация в штатном лаунчере | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/dhu-q05-integration-1.8/dhu-q05-integration-1.8.apk) |
| [Часы MCU](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/b216-mcu-clock-0.4.0) | [Игорь](https://t.me/IgorSpisivtsev) | Синхронизация времени и часового пояса | [ZIP](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/b216-mcu-clock-0.4.0/b216-mcu-clock-0.4.0.zip) |
| [Звук при звонках Bluetooth](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/b216-hfp-latency-0.2.1) | [Игорь](https://t.me/IgorSpisivtsev) | Коррекция задержки звука при разговоре | [ZIP](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/b216-hfp-latency-0.2.1/b216-hfp-latency-0.2.1.zip) |
| [QWidgets](https://github.com/wancheez/qwidgets) | [evg-zlg](https://t.me/evg_zlg) и [Wancheez](https://t.me/Wancheez) | Виджеты для главного экрана | [У автора](https://github.com/wancheez/qwidgets/releases/tag/v1.1.1) |

**Как выбрать перевод приборки.** Сначала сверьте прошивку с инструкцией. Выберите один перевод. Если другой модуль уже изменил ресурсы приборки, восстановите штатные файлы перед переходом.

**Если раньше использовали «Навигацию на приборке»**, [перенесите настройки масштаба](docs/modules/cluster-navigation.md). Для новой установки выберите [«Мост приборки»](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/cluster-bridge-0.9.22).

<details>
<summary>Архив моих разработок</summary>

[Голосовой помощник Q05](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-giga-asr-0.41-q05-app-label) — ранняя версия. Новая версия на GigaAM в разработке.

</details>

## Q05 Сервис

В простом режиме выберите задачу на главной. В расширенном откройте таблицу модулей, чтобы проверить версии и применить обновления. Переключатель режимов находится вверху экрана.

| Простой режим | Расширенный режим |
| --- | --- |
| [![Главная в светлой теме](screenshots/q05-service/01-home-light.png)](screenshots/q05-service/01-home-light.png) | [![Модули в тёмной теме](screenshots/q05-service/04-modules-dark.png)](screenshots/q05-service/04-modules-dark.png) |

[Оба режима в светлой и тёмной темах](screenshots/q05-service/README.md) · [Как установить и обновить](docs/modules/q05-service.md) · [Что изменилось](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-service-2.0.92)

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


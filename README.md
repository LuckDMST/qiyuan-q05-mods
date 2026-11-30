# Changan Qiyuan Q05 LU+ — русификация и модули

Здесь собраны русские переводы и модули для Changan Qiyuan Q05 Laser Ultra Plus: для центрального экрана, приборки и голосовых функций.

## Установка

1. Откройте страницу нужного модуля и скачайте файл.
2. Проверьте требования к автомобилю и программам.
3. Установите файл по инструкции модуля.
4. Для Android-модулей включите его в LSPosed только для указанных приложений.

> Перед включением русского интерфейса отключите в LSPosed другие русификаторы для тех же приложений. Для каждого приложения оставляйте включённым только один переводчик.

## Модули

| Назначение | Инструкция | Скачать |
| --- | --- | --- |
| Русский язык в меню, настройках и климате | [Q05 Русский интерфейс](docs/modules/russian-ui.md) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-ru-3.49/qiyuan-q05-russian-ui-3.49.apk) |
| Карта и подсказки Яндекс Навигатора на приборке | [Навигация на приборке](docs/modules/cluster-navigation.md) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/yandex-cluster-0.95-test/yandex-cluster-0.95-test.apk) · [Установщик Windows](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/yandex-cluster-0.95-test/Qiyuan-Q05-B216-Cluster-Navigation.zip) |
| Настройка размера приложений | [Масштаб приложений](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-app-scale-0.5-api102-preview) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-app-scale-0.5-api102-preview/q05-app-scale-0.5-api102-preview.apk) |
| Нижняя панель, плитки и разделение экрана | [Интерфейс и настройки](docs/modules/interface-tweaks.md) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-tweaks-v0.1.59-dock-edit/q05-interface-preview.apk) |
| Размер окна EzMod | [Рабочая область EzMod](docs/modules/app-workspace.md) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/app-workspace-code7/qiyuan-q05-app-workspace-code7.apk) |
| Русская озвучка отдельных фраз Алисы | [Русская озвучка Алисы](docs/modules/russian-voice.md) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/alice-voice-code10/qiyuan-q05-alice-voice-code10.apk) |
| Распознавание русской речи и команды автомобиля | [Q05 Голосовой помощник](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-giga-asr-0.41-q05-app-label) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-giga-asr-0.41-q05-app-label/q05-giga-asr-0.41-q05-app-label.apk) |
| Русский интерфейс нативной приборки | [Инструкция для приборки](docs/modules/native-cluster.md) | [Установщик Windows](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-ru-2026-11-21_04/Qiyuan-Q05-B216-Cluster-RU-Windows.zip) |
| Настройки и управление модулями | [Q05 Сервис](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/q05-service-1.0.1) | [APK](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-1.0.1/q05-service-1.0.1.apk) |

Для Android-модулей нужны головное устройство B216 и LSPosed. У отдельных модулей могут быть дополнительные требования — они указаны в инструкции.

Другие материалы: [русские реплики внешнего громкоговорителя во время зарядки](docs/modules/exterior-charge-voice.md), [перевод предупреждения кругового обзора](docs/modules/avm-magisk.md), [голосовой ввод Dicio](docs/modules/dicio-voice-input.md).

## Скриншоты

[Русский интерфейс на центральном экране](screenshots/russian-ui/README.md) · [Приборка до и после перевода](docs/modules/native-cluster.md#скриншоты-до-и-после)

![Настройки автомобиля, раздел «Вождение»](screenshots/russian-ui/01-driving.png)

## Примеры озвучки

[Русские реплики внешнего громкоговорителя при зарядке](docs/modules/exterior-charge-voice.md)

## Таблицы перевода

В папке [translations](translations/) лежат русские строки для приложений автомобиля. Название файла соответствует Android-пакету приложения.

Если нашли ошибку, [создайте Issue](https://github.com/LuckDMST/qiyuan-q05-mods/issues). Укажите модель автомобиля, модуль, экран и текст ошибки. Перед отправкой снимка скройте VIN, номера, имена, контакты и данные аккаунтов.

## Благодарности

- [Павлу](https://gitverse.ru/PavelAravin/q05ru) — за помощь с получением root-доступа к головному устройству.
- Автору проекта [changan-a06-ru-assistant](https://github.com/voronoff2803/changan-a06-ru-assistant) — за работу над голосовым помощником. Этот проект я изучал при разработке решения.
- Активным участникам обсуждения на [форуме 4PDA](https://4pda.to/forum/index.php?showtopic=1123480) — за обмен опытом по теме проекта.

# Русский интерфейс нативной приборки

[Скачать Q05 Сервис](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/q05-service-2.0.92/q05-service-2.0.92.apk) · [Что изменилось](https://github.com/LuckDMST/qiyuan-q05-mods/releases/tag/cluster-native-2026.12.12) · [Все модули](../../README.md)

Автор — [LuckDMST](https://github.com/LuckDMST)

Перевод подписей и предупреждений нативной Linux-приборки Changan Qiyuan Q05 B216.

## Варианты установки

- [Ресурсы для Q05 Сервиса](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-2026.12.12/q05-cluster-update.zip). Сервис скачает архив автоматически.
- [Самостоятельный установщик Windows x64](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-ru-2026-11-21_04/Qiyuan-Q05-B216-Cluster-RU-Windows.zip).

## Совместимость и доступ

Поддерживается ГУ B216 со сборкой `SWC.1371.RB216000004`. Для установки с компьютера нужен root-доступ к Linux T-Box. Root на Android для этого способа не требуется.

## Обновление через Q05 Сервис

1. Установите или обновите Q05 Сервис до версии 1.0.24 или новее.
2. На стоянке в режиме P откройте «Модули» → «Системные ресурсы Linux» → «Русский интерфейс приборки».
3. Выберите обновление ресурсов и подтвердите установку.

## Установка через Windows

1. Остановите автомобиль в P и подключите головное устройство к Windows по USB.
2. Распакуйте ZIP в папку с правом записи. Python, ADB и OpenSSH уже включены в архив.
3. Запустите `Start.cmd` и выберите **1. Проверить состояние приборки**.
4. Если подключение готово, выберите **2. Установить русский перевод**.
5. Для восстановления выберите пункт **3**. Пункт **4** проверяет или создаёт заводскую копию.

Установщик не перезагружает автомобиль или ГУ.

## Скриншоты до и после

В каждой паре открыта одна и та же карточка на одном автомобиле. Автомобиль стоит в P, скорость 0 км/ч, выбран режим «Эко» и тёмная тема. Между кадрами могут отличаться часы, заряд, температура и время поездки. Нажмите на кадр, чтобы открыть оригинал 1920×532.

| Экран | Штатные ресурсы | Русский перевод |
| --- | --- | --- |
| Мощность | [![Мощность: штатный экран](../../screenshots/cluster/power-zh.png)](../../screenshots/cluster/power-zh.png) | [![Мощность: русский перевод](../../screenshots/cluster/power-ru.png)](../../screenshots/cluster/power-ru.png) |
| Текущая поездка | [![Текущая поездка: штатный экран](../../screenshots/cluster/trip-zh.png)](../../screenshots/cluster/trip-zh.png) | [![Текущая поездка: русский перевод](../../screenshots/cluster/trip-ru.png)](../../screenshots/cluster/trip-ru.png) |
| Давление в шинах | [![Давление в шинах: штатный экран](../../screenshots/cluster/tires-zh.png)](../../screenshots/cluster/tires-zh.png) | [![Давление в шинах: русский перевод](../../screenshots/cluster/tires-ru.png)](../../screenshots/cluster/tires-ru.png) |
| Средняя скорость | [![Средняя скорость: штатный экран](../../screenshots/cluster/average-speed-zh.png)](../../screenshots/cluster/average-speed-zh.png) | [![Средняя скорость: русский перевод](../../screenshots/cluster/average-speed-ru.png)](../../screenshots/cluster/average-speed-ru.png) |

![Приборка на русском языке во время зарядки](../../screenshots/cluster/charging.png)

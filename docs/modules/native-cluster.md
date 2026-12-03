# Русский интерфейс нативной приборки

[Все модули](../../README.md)

Перевод подписей и предупреждений нативной Linux-приборки Changan Qiyuan Q05 B216.

## Скачать

- [Ресурсный архив для обновления через Q05 Сервис](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-2026.12.03/q05-cluster-update.zip). Требуется Q05 Сервис 1.0.24 или новее.
- [Самостоятельный установщик Windows x64](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-ru-2026-11-21_04/Qiyuan-Q05-B216-Cluster-RU-Windows.zip).

## Совместимость и доступ

Поддерживается ГУ B216 со сборкой `SWC.1371.RB216000004`. Root на Android не требуется. Для ручной установки через Windows нужен root-доступ к Linux T-Box.

## Обновление через Q05 Сервис

1. Установите или обновите Q05 Сервис до версии 1.0.24 или новее.
2. Откройте в Сервисе раздел приборки.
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
| Мощность | [![Мощность: штатный экран](../../screenshots/cluster/release-2026-11-20_15/power-zh.png)](../../screenshots/cluster/release-2026-11-20_15/power-zh.png) | [![Мощность: русский перевод](../../screenshots/cluster/release-2026-11-20_15/power-ru.png)](../../screenshots/cluster/release-2026-11-20_15/power-ru.png) |
| Текущая поездка | [![Текущая поездка: штатный экран](../../screenshots/cluster/release-2026-11-20_15/trip-zh.png)](../../screenshots/cluster/release-2026-11-20_15/trip-zh.png) | [![Текущая поездка: русский перевод](../../screenshots/cluster/release-2026-11-20_15/trip-ru.png)](../../screenshots/cluster/release-2026-11-20_15/trip-ru.png) |
| Давление в шинах | [![Давление в шинах: штатный экран](../../screenshots/cluster/release-2026-11-20_15/tires-zh.png)](../../screenshots/cluster/release-2026-11-20_15/tires-zh.png) | [![Давление в шинах: русский перевод](../../screenshots/cluster/release-2026-11-20_15/tires-ru.png)](../../screenshots/cluster/release-2026-11-20_15/tires-ru.png) |
| Средняя скорость | [![Средняя скорость: штатный экран](../../screenshots/cluster/release-2026-11-20_15/average-speed-zh.png)](../../screenshots/cluster/release-2026-11-20_15/average-speed-zh.png) | [![Средняя скорость: русский перевод](../../screenshots/cluster/release-2026-11-20_15/average-speed-ru.png)](../../screenshots/cluster/release-2026-11-20_15/average-speed-ru.png) |

![Приборка на русском языке во время зарядки](../../screenshots/cluster/charging-2026-11-20.png)

# Русский интерфейс нативной приборки

[Все модули](../../README.md)

Русские подписи и предупреждения водительской панели, а также правки разметки для нативного Linux HMI приборки.

## Скачать

- [Скачать установщик Windows x64](https://github.com/LuckDMST/qiyuan-q05-mods/releases/download/cluster-native-ru-2026-11-21_04/Qiyuan-Q05-B216-Cluster-RU-Windows.zip). Распакуйте ZIP и запустите `Start.cmd`.

## Что понадобится

ГУ B216 со сборкой `SWC.1371.RB216000004`. Root на Android не нужен. Для записи ресурсов требуется root-доступ к Linux T-Box.

## Установка и использование

1. Остановите автомобиль в P и подключите головное устройство к Windows по USB.
2. Распакуйте ZIP в папку с правом записи. В архиве уже есть Python, ADB и OpenSSH.
3. Откройте `Start.cmd` и выберите **1. Проверить состояние приборки**.
4. Если проверка прошла, выберите **2. Установить русский перевод**. Перед заменой установщик проверит или создаст заводскую копию.
5. Для восстановления используйте пункт **3**. Пункт **4** проверяет или создаёт заводскую копию.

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

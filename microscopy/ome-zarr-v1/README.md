# Локальные OME-Zarr образцы, версия 1

Готовые данные для повторного использования. Скачивать или собирать их при каждом запуске не нужно.

## Что открывать самому

| Каталог в `datasets/` | Размер (X × Y) | Содержимое |
| --- | --- | --- |
| `idr0054-c0-t0-z0-2048.zarr` | 2048 × 2048, uint8 | Реальная микроскопия IDR0054, T=0/C=0/Z=0, верхний левый crop, четыре XY-chunk |
| `idr0062-c0-z100.zarr` | 271 × 275, uint16 | Реальная микроскопия IDR0062, C=0/Z=100, полная выбранная XY-plane |

Оба `.zarr` — самостоятельные полные **в пределах указанного shape** NGFF 0.4/Zarr v2 образцы: YX, один уровень, Blosc/LZ4. Pixel values сохранены без изменений. Остальные каналы/Z/T и исходная pyramid не включены. Координаты локальные, в пикселях, физическая калибровка не переносилась. Это производные образцы, не полные оригинальные исследования.

Рядом лежат `*-raw.png` с исходными значениями (включая 16-bit PNG) и `*-preview.png` для просмотра. Для uint16 preview использовано окно 0–1500 → 0–255; это только визуализация. PNG можно использовать в обычном image workflow. OME-Zarr импорт в поставляемом AnnotateIt ещё не реализован — эти каталоги подготовлены для будущего microscopy workspace и текущих исследовательских инструментов. Экспертной разметки нет.

## Кэш для существующих тестов

`test-cache/real.zarr` и `multichunk.zarr` — побайтные копии **частично скачанных** исходных IDR sources с их оригинальной metadata. Они пригодны только вместе с inventory locks. Чтение вне inventory должно завершаться ошибкой; стандартный Zarr reader может ошибочно вернуть fill_value. Для ручного открытия используйте `datasets/`, а не этот кэш.

`test-cache/synthetic.zarr` — искусственные sparse YX группы a/b/c, два уровня hi/lo. Plane логически занимает 32 GiB, но почти все chunks отсутствуют законно; это тест fill_value/координат, не большой реальный dataset и не проверка памяти на 32 GiB payload.

Проверить весь набор (обычный Python, без внешних пакетов):

```powershell
python C:/repos/annotateit-demo-datasets/microscopy/ome-zarr-v1/manage.py verify
```

Восстановить кэш на рабочее место spike без сети (существующие отличающиеся файлы не перезаписываются):

```powershell
python C:/repos/annotateit-demo-datasets/microscopy/ome-zarr-v1/manage.py restore --repo C:/repos/AnnotateIt_npm
```

После восстановления worker/native tests используют те же локальные fixtures. Python `prepare` больше не скачивает эти chunks, но по своему контракту обновляет run/session и генерирует synthetic/snapshot. UI/verify evidence нужно получать заново для изменённого кода; готовые старые результаты не заменяют проверку. Venv, npm packages, браузеры и модельные веса в набор не входят.

Одноразовая пересборка при необходимости использует окружение предыдущего spike; сеть не нужна:

```powershell
C:/repos/AnnotateIt_npm/artifacts/ome-zarr-spike-r2/venv/Scripts/python.exe C:/repos/annotateit-demo-datasets/microscopy/ome-zarr-v1/manage.py build --repo C:/repos/AnnotateIt_npm
```

`manifest.json` содержит shape/dtype и pixel hashes, `checksums.json` — SHA-256 файлов. Начальные inventory проверяются до упаковки; полные производные Zarr проверены pixel-exact после повторного открытия. Binary payload хранится здесь локально; GitHub release/upload этой операцией не выполняется.

## Источники и лицензия

IDR study **idr0054**, image **5025553**, и IDR study **idr0062**, image **6001240**. Лицензия обоих sources — **CC BY 4.0**, как указано в [официальном OME каталоге](https://github.com/ome/ome-zarr-catalog/blob/main/public/zarr_samples.csv). Полные source URL и SHA-256 оригинальных файлов сохранены в `test-cache/*-lock.json`. Сохраняйте это указание источников и описание изменений при передаче образцов. Эти данные не принадлежат coastal-scene коллекции и не приписываются AnnotateIt.

Полные ссылки и условия: [LICENSE.txt](LICENSE.txt).

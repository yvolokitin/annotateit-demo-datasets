# VNWoodKnot

Compare live knots and dead knots using expert-marked rectangles. The source describes 519 live-knot, 496 dead-knot and 500 knot-free images. Ground-truth boxes use the YOLO text format.

## Download

Extract the original archive. Keep the upstream train, validation and test directories, including the knot-free class. The version used here is the June 2025 deposit.

From a clone of this repository, the following command verifies the SHA-256 of every download and joins any numbered parts.

```sh
python3 industrial/download.py vnwoodknot --output vnwoodknot
```

| Download | Size |
| --- | ---: |
| [vnwoodknot.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/vnwoodknot.zip) | 443.9 MB |

[Authors, original data and license](SOURCE.md) · [SHA-256 checksums](../SHA256SUMS.txt)

# VisA PCB4

Locate a board defect on a positive image and check for false alarms on an intact board. The source supplies 1,005 normal images, 100 anomalous images and a pixel mask for each anomalous image.

## Download

Extract the ZIP and open pcb4/Data/Images/ and pcb4/Data/Masks/. The file pcb4/image_anno.csv provides the source annotations and split_csv/ contains the three filtered upstream split tables.

From a clone of this repository, the following command verifies the SHA-256 of every download and joins any numbered parts.

```sh
python3 industrial/download.py visa-pcb4 --output visa-pcb4
```

| Download | Size |
| --- | ---: |
| [visa-pcb4.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/visa-pcb4.zip) | 235.6 MB |

[Authors, original data and license](SOURCE.md) · [SHA-256 checksums](../SHA256SUMS.txt)

# Ceramics Defects Detection

Distinguish a visibly defective ceramic tile from an acceptable one. The source describes 800 original examples per class and supplies classification labels through the directory layout. Multiple photographs can show the same physical tile.

## Download

Six numbered parts restore the complete upstream ZIP. Inside ceramics-defects-detection/database/, amostra/ holds the 1,600 originals. amostra_processada/ holds 7,000 processed training and 320 test images. Keep transformed copies with the source tile when evaluating a model.

From a clone of this repository, the following command verifies the SHA-256 of every download and joins any numbered parts.

```sh
python3 industrial/download.py ceramics-defects-detection --output ceramics-defects-detection
```

| Download | Size |
| --- | ---: |
| [ceramics-defects-detection.zip.part-001](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-001) | 1.07 GB |
| [ceramics-defects-detection.zip.part-002](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-002) | 1.07 GB |
| [ceramics-defects-detection.zip.part-003](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-003) | 1.07 GB |
| [ceramics-defects-detection.zip.part-004](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-004) | 1.07 GB |
| [ceramics-defects-detection.zip.part-005](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-005) | 1.07 GB |
| [ceramics-defects-detection.zip.part-006](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ceramics-defects-detection.zip.part-006) | 415.2 MB |

[Authors, original data and license](SOURCE.md) · [SHA-256 checksums](../SHA256SUMS.txt)

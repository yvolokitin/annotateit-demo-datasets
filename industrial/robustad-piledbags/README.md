# RobustAD PiledBags

Inspect whether a tray of packets is correctly packed. The source labels 1,020 images as normal and 690 as anomalous. The label applies to the whole image. The test splits vary inspection conditions such as lighting, background and pose.

## Download

Each ZIP extracts independently. Extract all split ZIPs to the same directory to restore the complete upstream PiledBags tree, including the seven JSONL manifests. Individual archives can also be downloaded for a particular split.

From a clone of this repository, the following command verifies the SHA-256 of every download and joins any numbered parts.

```sh
python3 industrial/download.py robustad-piledbags --output robustad-piledbags
```

| Download | Size |
| --- | ---: |
| [robustad-piledbags-test0-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test0-01.zip) | 1.11 GB |
| [robustad-piledbags-test1-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test1-01.zip) | 1.26 GB |
| [robustad-piledbags-test2-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test2-01.zip) | 1.57 GB |
| [robustad-piledbags-test2-02.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test2-02.zip) | 702.0 MB |
| [robustad-piledbags-test3-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test3-01.zip) | 959.4 MB |
| [robustad-piledbags-test4-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test4-01.zip) | 905.8 MB |
| [robustad-piledbags-test5-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-test5-01.zip) | 1.48 GB |
| [robustad-piledbags-train-01.zip](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/robustad-piledbags-train-01.zip) | 1.42 GB |

[Authors, original data and license](SOURCE.md) · [SHA-256 checksums](../SHA256SUMS.txt)

# Industrial visual inspection datasets

Five photographic datasets for quality-control demonstrations. The release stores copies of the source data. Each dataset page describes its annotations, positive and negative examples, license and download format.

| Dataset | Contents | Download size |
| --- | --- | ---: |
| [Commercial Bottles](commercial-bottles/README.md) | 5,431 photographs | 18.45 GB |
| [VisA PCB4](visa-pcb4/README.md) | 1,105 photographs and 100 masks | 235.6 MB |
| [VNWoodKnot](vnwoodknot/README.md) | 1,515 photographs | 443.9 MB |
| [RobustAD PiledBags](robustad-piledbags/README.md) | 1,710 photographs | 9.41 GB |
| [Ceramics Defects Detection](ceramics-defects-detection/README.md) | 1,600 original photographs, plus processed images | 5.78 GB |

[Open the GitHub release](https://github.com/yvolokitin/demo-datasets/releases/tag/industrial-inspection-v1) · [Download the helper and catalog](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/industrial-download-tools.zip) · [Archive checksums](SHA256SUMS.txt)

The download helper requires Python 3.9 or later and uses the standard library. Unzip the helper bundle, then run the following command from its directory. Change the dataset name to download another collection.

```sh
python3 download.py visa-pcb4 --output visa-pcb4
```

To download manually, open a dataset page. Files ending in .part-001, .part-002 and so on are consecutive byte ranges of one ZIP. Join them in filename order before extraction. RobustAD uses independent ZIPs by split. Each source and its license are credited in the [release attribution](https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/ATTRIBUTION.md).

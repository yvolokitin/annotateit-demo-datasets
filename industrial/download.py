"""Download and verify one industrial dataset from the public GitHub release."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
from urllib.request import Request, urlopen


HERE = Path(__file__).resolve().parent
BASE = "https://github.com/yvolokitin/demo-datasets/releases/download/industrial-inspection-v1/"
BLOCK = 1024 * 1024


def download_part(part, output, total_digest):
    request = Request(BASE + part["name"], headers={"User-Agent": "industrial-dataset-downloader"})
    start = output.tell()
    for attempt in range(3):
        digest = hashlib.sha256()
        candidate = total_digest.copy()
        try:
            with urlopen(request, timeout=120) as source:
                while block := source.read(BLOCK):
                    output.write(block)
                    digest.update(block)
                    candidate.update(block)
            if output.tell() - start != part["bytes"] or digest.hexdigest() != part["sha256"]:
                raise ValueError("Downloaded bytes differ from the catalog for " + part["name"])
            return candidate
        except (OSError, EOFError, ValueError):
            if attempt == 2:
                raise
            output.seek(start)
            output.truncate()
            time.sleep(2 ** attempt)


def transfer(group, directory):
    path = directory / group["filename"]
    existing = path.exists()
    print(("Checking " if existing else "Downloading ") + path.name, flush=True)
    total_digest = hashlib.new(group.get("checksum_algorithm", "sha256"))
    temp_path = None
    try:
        if existing:
            with path.open("rb") as source:
                for part in group["parts"]:
                    remaining = part["bytes"]
                    digest = hashlib.sha256()
                    while remaining:
                        block = source.read(min(BLOCK, remaining))
                        if not block:
                            raise ValueError(f"{path}: existing file is truncated")
                        digest.update(block)
                        total_digest.update(block)
                        remaining -= len(block)
                    if digest.hexdigest() != part["sha256"]:
                        raise ValueError(f"{path}: existing file differs at {part['name']}")
                if source.read(1):
                    raise ValueError(f"{path}: existing file has extra bytes")
        else:
            with tempfile.NamedTemporaryFile(dir=directory, delete=False) as output:
                temp_path = Path(output.name)
                for part in group["parts"]:
                    print("  " + part["name"], flush=True)
                    total_digest = download_part(part, output, total_digest)
        if group.get("checksum") and total_digest.hexdigest() != group["checksum"]:
            raise ValueError(f"{path}: original file checksum differs")
        if temp_path:
            # Reserve the destination before the atomic rename, including on FAT volumes.
            with path.open("xb"):
                pass
            try:
                os.replace(temp_path, path)
            except OSError:
                path.unlink()
                raise
        print("Verified " + path.name, flush=True)
    finally:
        if temp_path:
            temp_path.unlink(missing_ok=True)


def main():
    catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=sorted(catalog["datasets"]))
    parser.add_argument("--output", type=Path, default=Path.cwd())
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    notice = (HERE / args.dataset / "SOURCE.md").read_bytes()
    dest = args.output / (args.dataset + "-SOURCE.md")
    try:
        with dest.open("xb") as file:
            file.write(notice)
    except FileExistsError:
        if dest.read_bytes() != notice:
            parser.error(f"{dest} already exists with different contents")
    for group in catalog["datasets"][args.dataset]:
        transfer(group, args.output)


if __name__ == "__main__":
    main()

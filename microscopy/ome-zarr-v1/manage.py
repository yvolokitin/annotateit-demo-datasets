"""Local dataset pack: build once from existing artifacts, verify, restore fixtures."""
import argparse
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_checked(source, target):
    if target.exists():
        if digest(source) != digest(target):
            raise ValueError(f'Refusing to overwrite different file: {target}')
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def verify():
    entries = json.loads((HERE / 'checksums.json').read_text())
    for name, expected in entries.items():
        path = (HERE / name).resolve()
        if not path.is_relative_to(HERE) or digest(path) != expected:
            raise ValueError(f'Checksum mismatch: {name}')
    return len(entries)


def restore(repo):
    verify()
    source = HERE / 'test-cache'
    target = repo / 'artifacts/ome-zarr-spike-r2'
    # Preflight the entire copy before creating anything; never replace local changes.
    files = [p for p in source.rglob('*') if p.is_file()]
    for path in files:
        destination = target / path.relative_to(source)
        if destination.exists() and digest(path) != digest(destination):
            raise ValueError(f'Local fixture differs: {destination}')
    for path in files:
        copy_checked(path, target / path.relative_to(source))
    print(f'Restored/verified {len(files)} fixture files; no network used.')


def build(repo):
    import numpy as np
    import zarr
    from numcodecs import Blosc
    from PIL import Image

    artifacts = repo / 'artifacts/ome-zarr-spike-r2'
    for folder, lock_name in [('real.zarr', 'fixture-lock.json'), ('multichunk.zarr', 'multichunk-lock.json')]:
        lock_path = repo / 'scripts/ome-zarr-spike' / lock_name
        lock = json.loads(lock_path.read_text())
        for key, entry in lock['files'].items():
            source = artifacts / folder / key
            assert source.stat().st_size == entry['bytes'] and digest(source) == entry['sha256'], key
            copy_checked(source, HERE / 'test-cache' / folder / key)
        copy_checked(lock_path, HERE / 'test-cache' / lock_name)
    synthetic_lock = artifacts / 'synthetic-lock.json'
    for key, expected in json.loads(synthetic_lock.read_text()).items():
        source = artifacts / 'synthetic.zarr' / key
        assert digest(source) == expected, key
        copy_checked(source, HERE / 'test-cache/synthetic.zarr' / key)
    copy_checked(synthetic_lock, HERE / 'test-cache/synthetic-lock.json')
    datasets = []
    for name, folder, selection, chunks, source_id in [
        ('idr0054-c0-t0-z0-2048', 'multichunk.zarr', (0, 0, 0, slice(0, 2048), slice(0, 2048)), (1024, 1024), 'idr0054A/5025553'),
        ('idr0062-c0-z100', 'real.zarr', (0, 100, slice(None), slice(None)), (275, 271), 'idr0062A/6001240'),
    ]:
        pixels = zarr.open_array(str(artifacts / folder / '0'), mode='r')[selection]
        with tempfile.TemporaryDirectory(prefix='ome-demo-') as temp:
            staging = Path(temp)
            group = zarr.open_group(str(staging / f'{name}.zarr'), mode='w')
            group.create_dataset('0', data=pixels, chunks=chunks, compressor=Blosc(cname='lz4', clevel=5, shuffle=1), dimension_separator='/')
            group.attrs['multiscales'] = [{'version': '0.4', 'name': name, 'axes': [{'name': 'y', 'type': 'space'}, {'name': 'x', 'type': 'space'}], 'datasets': [{'path': '0', 'coordinateTransformations': [{'type': 'scale', 'scale': [1, 1]}]}]}]
            group.attrs['provenance'] = {'source': f'https://uk1s3.embassy.ebi.ac.uk/idr/zarr/v0.4/{source_id}.zarr', 'license': 'CC BY 4.0', 'changes': 'Selected one plane, cropped XY for IDR0054, retained pixel values, rewrote as YX single level. Coordinates are local pixel indices; physical calibration intentionally omitted.'}
            reread = zarr.open_array(str(staging / f'{name}.zarr/0'), mode='r')[:]
            assert np.array_equal(pixels, reread)
            Image.fromarray(pixels).save(staging / f'{name}-raw.png')
            preview = pixels if pixels.dtype == np.uint8 else np.floor(np.clip(pixels.astype(float) / 1500, 0, 1) * 255 + 0.5).astype('uint8')
            Image.fromarray(preview).save(staging / f'{name}-preview.png')
            for path in staging.rglob('*'):
                if path.is_file():
                    copy_checked(path, HERE / 'datasets' / path.relative_to(staging))
        datasets.append({'id': name, 'shapeYX': list(pixels.shape), 'dtype': str(pixels.dtype), 'rawPixelSha256': hashlib.sha256(pixels.tobytes()).hexdigest(), 'completeWithinDeclaredShape': True, 'expertAnnotations': False})
    manifest = {'version': 1, 'datasets': datasets, 'sourceCatalog': 'https://github.com/ome/ome-zarr-catalog/blob/main/public/zarr_samples.csv', 'cacheWarning': 'test-cache real sources are partial acquisitions: never treat absent chunks as background. synthetic.zarr is intentionally sparse with 32 GiB logical planes.'}
    (HERE / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    # Inventory includes the usage scripts and notices, not itself.
    checksums = {p.relative_to(HERE).as_posix(): digest(p) for p in sorted(HERE.rglob('*')) if p.is_file() and p.name != 'checksums.json' and '__pycache__' not in p.parts}
    (HERE / 'checksums.json').write_text(json.dumps(checksums, indent=2) + '\n', encoding='utf-8')
    print(f'Built/verified {len(datasets)} complete datasets; {verify()} checksums.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['build', 'verify', 'restore'])
    parser.add_argument('--repo', type=Path)
    args = parser.parse_args()
    if args.command == 'verify':
        print(f'OK: {verify()} checksums')
    elif args.repo is None:
        parser.error('--repo is required for build/restore')
    elif args.command == 'build':
        build(args.repo.resolve())
    else:
        restore(args.repo.resolve())

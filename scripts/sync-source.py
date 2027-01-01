#!/usr/bin/env python3
"""Preview source updates; --apply copies changed files without deleting either tree."""
import argparse
import hashlib
from pathlib import Path
import shutil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source', type=Path, default=Path.home() / 'robotics_ws/master_ros2/src')
parser.add_argument('--apply', action='store_true', help='Copy changes after reviewing the preview')
args = parser.parse_args()
destination = Path(__file__).resolve().parents[1] / 'courses/01-mastering-ros2-part1/ros2_ws/src'
allowed = {'.cpp', '.hpp', '.h', '.xml', '.msg', '.srv', '.action', '.py', '.yaml', '.yml', '.md'}
for package in ('master_ros2_interface', 'master_ros2_pkg'):
    source = args.source / package
    if not (source / 'package.xml').is_file():
        parser.error(f'Missing package.xml in {source}')
    for path in sorted(source.rglob('*')):
        if path.is_symlink():
            parser.error(f'Review symlink manually: {path}')
        relative = path.relative_to(source)
        if any(part.startswith('.') or part in {'build', 'install', 'log', '__pycache__'} for part in relative.parts):
            continue
        if not path.is_file() or (path.suffix not in allowed and path.name != 'CMakeLists.txt'):
            continue
        target = destination / package / relative
        if target.exists() and hashlib.sha256(path.read_bytes()).digest() == hashlib.sha256(target.read_bytes()).digest():
            continue
        print(('COPY' if args.apply else 'WOULD COPY'), f'{package}/{relative}')
        if args.apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
print('Review git diff, rebuild, rerun smoke tests, and update progress before committing.')

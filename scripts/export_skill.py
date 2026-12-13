#!/usr/bin/env python3
"""Create a local review ZIP from an explicit package-file allowlist; never publish."""

import argparse
import os
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.generate import PACKAGE, outputs, generate


def export_skill(destination, root=ROOT):
    destination=Path(destination).resolve()
    package=(root/PACKAGE).resolve()
    if package==destination or package in destination.parents:
        raise ValueError('Export destination must be outside the installed package.')
    if generate(root,check=True):
        raise ValueError('Regenerate artifacts before exporting.')
    paths={PACKAGE/'SKILL.md',*(p for p in outputs(root) if PACKAGE in p.parents)}
    entries=[]
    for relative in sorted(paths):
        path=root/relative
        if not path.is_file() or path.is_symlink() or package not in path.resolve().parents:
            raise ValueError('Unsafe or missing allowlisted file: '+str(relative))
        if any((root/Path(*relative.parts[:i])).is_symlink() for i in range(1,len(relative.parts))):
            raise ValueError('Symlinked package paths are not exported.')
        entries.append((PACKAGE.name+'/'+str(relative.relative_to(PACKAGE)),path.read_bytes()))
    destination.parent.mkdir(parents=True,exist_ok=True)
    handle,temp=tempfile.mkstemp(prefix='.pwig-export-',suffix='.zip',dir=destination.parent)
    os.close(handle)
    try:
        with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
            for name,data in entries:
                info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED;info.create_system=3;info.external_attr=0o100644<<16
                archive.writestr(info,data)
        os.replace(temp,destination)
    finally:
        if Path(temp).exists():Path(temp).unlink()
    return [name for name,_ in entries]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    from scripts.validate import validate_repo
    validate_repo(ROOT)
    print(f'Created local review archive with {len(export_skill(args.output))} allowlisted files: {args.output}')


if __name__=='__main__':main()

#!/usr/bin/env python3
"""Estimate context size offline; optionally tokenize with a verified local cl100k table."""

import argparse
import hashlib
import json
import math
import os
import tempfile
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
PACKAGE=ROOT/'skills/persian-web-interface-guidelines'
TABLE_URL='https://openaipublic.blob.core.windows.net/encodings/cl100k_base.tiktoken'
TABLE_HASH='223921b76ee99bde995b7ff738513eef100fb51d18c93597a113bcffe865b2a7'


def measure(encode, exact=False):
    paths=[PACKAGE/'SKILL.md',*sorted((PACKAGE/'references').glob('*.md'))]
    counts={str(p.relative_to(PACKAGE)):encode(p.read_text(encoding='utf-8')) for p in paths}
    core=sum(v for k,v in counts.items() if not (k.endswith('-examples.md') or k=='references/examples.md'))
    return {'files':counts,'entrypoint_and_all_active_topics':core,'entrypoint_all_topics_and_examples':sum(counts.values()),'entrypoint_target':[1500,2500],'entrypoint_within_target':1500<=counts['SKILL.md']<=2500 if exact else None}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bpe-file',type=Path,help='Optional locally obtained cl100k_base.tiktoken file; this script never downloads it.')
    args=parser.parse_args()
    if args.bpe_file:
        import tiktoken
        data=args.bpe_file.read_bytes()
        if hashlib.sha256(data).hexdigest()!=TABLE_HASH:
            parser.error('Tokenizer table SHA-256 does not match the pinned tiktoken table.')
        with tempfile.TemporaryDirectory() as cache:
            (Path(cache)/hashlib.sha1(TABLE_URL.encode()).hexdigest()).write_bytes(data)
            with patch.dict(os.environ,{'TIKTOKEN_CACHE_DIR':cache}), patch('socket.socket',side_effect=RuntimeError('Network access is disabled')):
                encoding=tiktoken.get_encoding('cl100k_base')
                report=measure(lambda text:len(encoding.encode(text)), exact=True)
        report['method']='cl100k_base with a verified local table; other models/tokenizers may differ'
    else:
        report=measure(lambda text:math.ceil(len(text.encode('utf-8'))/4))
        report['method']='rough UTF-8 bytes / 4 estimate; Persian text and model tokenizers can differ substantially'
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()

import argparse
import json
from collections import Counter
from ipaddress import ip_address
from pathlib import Path


def analyze(lines, threshold=5):
    if threshold < 1:
        raise ValueError('threshold must be positive')
    failures = Counter()
    skipped = 0
    for line in lines:
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError('expected object')
            if event.get('event') != 'authentication_failure':
                continue
            source = str(ip_address(event['source_ip']))
            failures[source] += 1
        except (ValueError, KeyError, TypeError):
            skipped += 1
    return {'failed_authentications': sum(failures.values()), 'skipped_records': skipped,
            'alerts': [{'source_ip': ip, 'count': count, 'technique': 'T1110 (candidate)'}
                       for ip, count in sorted(failures.items()) if count >= threshold]}


def main():
    parser = argparse.ArgumentParser(description='Triage normalized authentication JSONL logs locally')
    parser.add_argument('file', type=Path)
    parser.add_argument('--threshold', type=int, default=5)
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error('threshold must be positive')
    try:
        with args.file.open(encoding='utf-8') as stream:
            print(json.dumps(analyze(stream, args.threshold), indent=2))
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f'Input error: {exc}\n')


if __name__ == '__main__':
    main()

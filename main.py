import argparse
import json
from pathlib import Path
from collections import Counter
from src.reviewer import review_file, review_content, supported
from src.git_utils import changed_files, file_diff

def main():
    parser = argparse.ArgumentParser(description='AI infrastructure reviewer')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--files', nargs='+')
    group.add_argument('--base')
    parser.add_argument('--head', default='HEAD')
    parser.add_argument('--output', default='reports/review-report.json')
    args = parser.parse_args()
    reports, errors, skipped = [], [], []
    if args.base:
        base, head, paths = changed_files(args.base, args.head)
    else:
        paths = args.files
    for path in paths:
        if not supported(path):
            skipped.append(path)
            continue
        print('Reviewing:', repr(path), flush=True)
        try:
            reports.append(review_content(path, file_diff(base, head, path), 'diff') if args.base else review_file(path))
        except Exception as exc:
            errors.append({'file': path, 'error_type': type(exc).__name__})
            print('Review failed:', type(exc).__name__)
    counts = Counter(f['severity'] for r in reports for f in r['findings'])
    report = {'status': 'partial_failure' if errors else 'complete', 'severity_counts': {s: counts[s] for s in ('CRITICAL','HIGH','MEDIUM','LOW','INFO')}, 'reviews': reports, 'errors': errors, 'skipped': skipped}
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report['severity_counts'], indent=2))
    print('Report:', output)
    return int(bool(errors))

if __name__ == '__main__':
    raise SystemExit(main())

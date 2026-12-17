import subprocess

def git(*args):
    return subprocess.run(['git', *args], check=True, capture_output=True, timeout=30).stdout.decode('utf-8')

def changed_files(base, head):
    base_sha = git('rev-parse', '--verify', '--end-of-options', base+'^{commit}').strip()
    head_sha = git('rev-parse', '--verify', '--end-of-options', head+'^{commit}').strip()
    ancestor = git('merge-base', base_sha, head_sha).strip()
    names = git('diff', '--no-renames', '--name-only', '-z', '--diff-filter=AM', ancestor, head_sha, '--').split('\0')
    return ancestor, head_sha, [n for n in names if n]

def file_diff(base, head, path):
    return git('--literal-pathspecs', 'diff', '--no-ext-diff', '--no-textconv', '--unified=3', base, head, '--', path)

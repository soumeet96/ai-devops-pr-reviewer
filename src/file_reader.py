from pathlib import Path
MAX_BYTES = 10000

def read_file(file_path):
    path = Path(file_path)
    if path.is_symlink() or not path.is_file():
        raise ValueError('Expected a regular file')
    with path.open('rb') as f:
        content = f.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise ValueError('File exceeds review size limit')
    return content.decode('utf-8')

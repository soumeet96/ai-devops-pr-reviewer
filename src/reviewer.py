import json
from pathlib import Path
from src.file_reader import read_file, MAX_BYTES
from src.llm_client import ask_llm

def detect_file_type(file_path):
    path = Path(file_path)
    if path.suffix == '.tf': return 'Terraform'
    if path.name == 'Dockerfile' or path.name.startswith('Dockerfile.'): return 'Docker'
    if path.suffix in ('.yaml', '.yml'): return 'YAML configuration'
    return 'Unsupported'

def supported(path):
    return detect_file_type(path) != 'Unsupported' and not any(p.startswith('.') for p in Path(path).parts) and not any(s in Path(path).name.lower() for s in ('secret', 'credential', 'password'))

def review_content(path, content, mode='file'):
    if not supported(path): raise ValueError('Unsupported or excluded file')
    if len(content.encode('utf-8')) > MAX_BYTES: raise ValueError('Input exceeds review size limit')
    prompt = ('Identify security, reliability and configuration issues supported by the supplied data. '
              'Distinguish assumptions from evidence. Do not infer absent settings from a partial diff. '
              'Return an empty findings list if nothing is supported. Never echo secrets.\n'
              + json.dumps({'file': path, 'type': detect_file_type(path), 'mode': mode, 'data': content}))
    result, metrics = ask_llm(prompt)
    return {'file': path, 'source': 'ai_advisory', 'findings': result.model_dump()['findings'], 'metrics': metrics}

def review_file(path):
    return review_content(path, read_file(path))

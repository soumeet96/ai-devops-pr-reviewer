import pytest
from pydantic import ValidationError
from src.models import Finding, ReviewResult
from src.reviewer import supported, review_content
from src.file_reader import read_file
from src.git_utils import changed_files, file_diff
import subprocess

@pytest.mark.parametrize('path,expected', [('main.tf',True),('deploy.yaml',True),('Dockerfile',True),('README.md',False),('secrets.yaml',False),('.github/workflows/ci.yml',False)])
def test_filter(path,expected):
    assert supported(path) == expected

def test_invalid_severity():
    with pytest.raises(ValidationError):
        Finding(severity='BAD',category='security',issue='x',evidence='x',recommendation='x')

def test_empty():
    assert ReviewResult(findings=[]).findings == []

def test_missing_file(tmp_path):
    with pytest.raises(ValueError): read_file(tmp_path/'missing')

def test_large_input():
    with pytest.raises(ValueError): review_content('main.tf','x'*10001)

def test_review_mock(monkeypatch):
    monkeypatch.setattr('src.reviewer.ask_llm', lambda prompt: (ReviewResult(findings=[]), {'input_tokens':10}))
    assert review_content('main.tf','resource {}')['source'] == 'ai_advisory'

def test_git_diff(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    def g(*args): subprocess.run(['git',*args],check=True,capture_output=True)
    g('init'); g('config','user.email','test@example.com'); g('config','user.name','Test')
    (tmp_path/'main.tf').write_text('# old\n'); g('add','.'); g('commit','-m','base')
    (tmp_path/'main.tf').write_text('# new\n'); g('add','.'); g('commit','-m','head')
    base,head,paths=changed_files('HEAD~1','HEAD')
    assert paths == ['main.tf']
    assert '+# new' in file_diff(base,head,'main.tf')

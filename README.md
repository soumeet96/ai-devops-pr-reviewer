# AI-powered DevOps PR Reviewer

Local-first infrastructure review using Ollama, Qwen3, Python and Pydantic. AI findings are advisory; Trivy misconfiguration results are separate deterministic scanner observations, not proof of exploitability.

## Architecture
```mermaid
flowchart TD
 A[Git diff or local files] --> B[Filter and size check]
 B --> C[Ollama structured output]
 C --> D[Pydantic validation]
 D --> E[JSON report and token metrics]
 A --> F[Trivy config scan]
 F --> G[Separate scanner JSON]
```

## Demo & Results

### 1. Automated GitHub Actions Workflow

The infrastructure review pipeline runs automatically
when a pull request is created or updated.

The demonstration workflow completed successfully
in **2 minutes and 9 seconds**.

![GitHub Actions Workflow](docs/screenshots/github-actions-success.png)

[View successful workflow execution](https://github.com/soumeet96/ai-devops-pr-reviewer/actions/runs/50018797780)

### 2. AI-Powered Infrastructure Analysis

Ollama and Qwen3 analyze infrastructure configurations,
generating Pydantic-validated findings with severity,
supporting evidence and remediation recommendations.

![AI Review Output](docs/screenshots/ai-review-output.png)

### 3. Trivy Misconfiguration Scanning

Trivy complements the LLM-generated advisory findings
with deterministic infrastructure misconfiguration checks.

![Trivy Scan Output](docs/screenshots/trivy-scan-output.png)

## Local setup
Python 3.12, Git, Ollama and optionally Trivy. Start Ollama and pull `qwen3:4b`.
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
ollama pull qwen3:4b
python -m pytest -q
python main.py --files examples/kubernetes/insecure-deployment.yaml examples/terraform/insecure-sg.tf examples/docker/Dockerfile
python main.py --base main --head HEAD
trivy config --format json --output reports/trivy-report.json examples
```
The diff command requires both refs to exist. It compares the merge base to the head and reviews added/modified files; deletions are omitted. The scanner example scans full fixtures, not just changed files. The fixtures are deliberately insecure; never deploy them.

## CI
The PR workflow uses an ephemeral GitHub-hosted runner with read-only token permissions, no repository secrets, and a local CPU model. It runs tests, reviews Git diffs, scans examples and uploads separate reports. CPU inference can be slow. Review workflow and action changes before trusting their results. Pin actions to reviewed immutable commit SHAs for production. No automatic write-enabled PR comment is configured: a maintainer can manually post a sanitized summary after inspecting the artifact. Never attach a persistent personal runner to public PRs.

## Limitations and security
Schema validation does not verify factual correctness. Diff context is incomplete. Prompt injection remains possible; prompts are not a security boundary. Filename exclusions and input limits reduce exposure but do not detect all secrets. Use synthetic or approved sanitized inputs only; inspect output before sharing. CI artifacts may contain sensitive evidence if real infrastructure is scanned. No automatic deployment blocking or remediation. No accuracy or performance claims until evaluated. Failed reviews are recorded separately and return nonzero. The Trivy workflow version and live integration require verification on GitHub.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Qwen3%204B-black)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063?logo=pydantic)
![Trivy](https://img.shields.io/badge/Trivy-Security-1904DA?logo=trivy)
![GitHub Actions](https://github.com/soumeet96/ai-devops-pr-reviewer/actions/workflows/review.yml/badge.svg)
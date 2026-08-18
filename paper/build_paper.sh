#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python - <<'PY'
from pathlib import Path
s=Path('Eureka_Report_EN.md').read_text()
i=s.index('## Abstract')
Path('.paper_body.md').write_text(s[i:])
PY
pandoc .paper_body.md \
  --from markdown+tex_math_dollars \
  --standalone --citeproc \
  --bibliography=references.bib \
  --resource-path=.. \
  -H eureka_header.tex \
  -M title='Eureka: Task-Conditioned Meta-Agent Orchestration for Scientific Discovery' \
  -V geometry:margin=0.72in \
  -V papersize=letter \
  --pdf-engine=xelatex \
  -o Eureka_Report_EN.pdf
rm -f .paper_body.md

"""Validate this standalone skill package without infrastructure or model calls."""
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
version = (root / 'VERSION').read_text().strip()
assert re.fullmatch(r'\d+\.\d+\.\d+', version)
text = (root / 'plugins/springwinter/skills/springwinter/SKILL.md').read_text()
frontmatter = text.split('---', 2)[1]
assert re.search(r'^name: springwinter$', frontmatter, re.M)
description = re.search(r'^description: (.+)$', frontmatter, re.M).group(1)
assert 1 <= len(description) <= 1024
for name in ('plugin.json', '.claude-plugin/plugin.json'):
    manifest = json.loads((root / 'plugins/springwinter' / name).read_text())
    assert manifest['name'] == 'springwinter' and manifest['version'] == version
    assert manifest['license'] == 'Apache-2.0'
    assert manifest['repository'] == 'https://github.com/SpringWinter-Research/skills'
for name in ('.agents/plugins/marketplace.json', '.claude-plugin/marketplace.json'):
    catalog = json.loads((root / name).read_text())
    assert catalog['name'] == 'springwinter'
    assert catalog['plugins'][0]['name'] == 'springwinter'
assert 'Apache License' in (root / 'LICENSE').read_text()
print('Skill, versions, manifests, catalogs and approved license passed')

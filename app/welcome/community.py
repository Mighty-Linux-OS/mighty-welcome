# SPDX-License-Identifier: GPL-3.0-or-later
"""Public project and support destinations. Empty means unavailable, never a fake payee."""
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

DONATION_METHODS = {
    'usdc-base': ('USDC', 'Base', 1, r'0x[0-9a-fA-F]{40}'),
    'usdt-solana': ('USDT', 'Solana', 2, r'[1-9A-HJ-NP-Za-km-z]{32,44}'),
}

def load(path=None):
    path=Path(path) if path else Path(__file__).with_name('community.json')
    data=json.loads(path.read_text())
    for project in data['projects']:
        if not all(isinstance(project.get(k),str) and project[k].strip() for k in ('name','description_en','description_es','url')):
            raise ValueError('Incomplete public project')
        url=urlsplit(project['url'])
        if url.scheme!='https' or not url.hostname or url.username or url.password:raise ValueError('Expected official HTTPS project URL')
    donations = data['donations']
    if not isinstance(donations, dict) or donations.keys() - DONATION_METHODS.keys():
        raise ValueError('Unknown contribution method')
    for method, address in donations.items():
        pattern = DONATION_METHODS[method][3]
        if not isinstance(address, str) or not re.fullmatch(pattern, address):
            raise ValueError('Invalid public address for ' + method)
    return data

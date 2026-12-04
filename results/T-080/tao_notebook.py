# -*- coding: utf-8 -*-
"""T-080: chuyển nguồn dạng `# %%` (rca_v082_nguon.py) thành notebook Jupyter (rca_v082.ipynb), không cần thư viện ngoài.

  python -B tao_notebook.py [nguon.py] [ra.ipynb]

Ô bắt đầu bằng `# %% [markdown]` là ô chữ (bỏ tiền tố `# ` mỗi dòng); `# %%` là ô mã.
"""
import json
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent


def tach_o(van_ban):
    o, loai, dong = [], None, []
    for d in van_ban.split('\n'):
        if d.startswith('# %%'):
            if loai is not None:
                o.append((loai, dong))
            loai, dong = ('markdown' if '[markdown]' in d else 'code'), []
            continue
        if loai is None:
            continue
        dong.append(d)
    if loai is not None:
        o.append((loai, dong))
    ra = []
    for loai, dong in o:
        while dong and not dong[-1].strip():
            dong.pop()
        while dong and not dong[0].strip():
            dong.pop(0)
        if loai == 'markdown':
            dong = [d[2:] if d.startswith('# ') else d.lstrip('#') for d in dong]
        if dong:
            ra.append((loai, dong))
    return ra


def tao(nguon, dich):
    cells = []
    for loai, dong in tach_o(Path(nguon).read_text(encoding='utf-8')):
        src = [d + '\n' for d in dong[:-1]] + [dong[-1]]
        c = {'cell_type': loai, 'metadata': {}, 'source': src}
        if loai == 'code':
            c.update(execution_count=None, outputs=[])
        cells.append(c)
    nb = {'cells': cells, 'nbformat': 4, 'nbformat_minor': 5,
          'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                       'language_info': {'name': 'python'}}}
    for i, c in enumerate(cells):
        c['id'] = f'o{i:02d}'
    Path(dich).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return len(cells), sum(1 for c in cells if c['cell_type'] == 'code')


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    nguon = sys.argv[1] if len(sys.argv) > 1 else DAY / 'rca_v082_nguon.py'
    dich = sys.argv[2] if len(sys.argv) > 2 else DAY / 'rca_v082.ipynb'
    n, m = tao(nguon, dich)
    print(f'{dich}: {n} ô ({m} ô mã)')

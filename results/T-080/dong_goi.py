# -*- coding: utf-8 -*-
"""T-080: dựng thư mục gói notebook (SPEC bản 4, đầu ra `dong_goi.py`). Chỉ đọc nguồn, ghi vào thư mục đích mới.

  python -B dong_goi.py --dich D:/RCA-archive/T-080/goi/rca-v082 [--zip D:/RCA-archive/T-080/rca-v082.zip]
  python -B dong_goi.py --dich D:/RCA-archive/T-080/goi/rca-v082 --chi-notebook [--zip ...]   (chỉ thay notebook)

Bố cục gói:
  src/{m1,m1_ft,p3}/            bản chụp mã goc-12 (bỏ tests, __pycache__)
  wheels/                       drain3, cachetools, jsonpickle (cài offline)
  cau-hinh/                     V082-V066+H8a.json, m1-p7-config.json
  ca/cases/<ca>/                gói ca thô (6 file, kiểm theo manifest.json)
  ca/bo-sung/<ca>/              prometheus-bo-sung.json
  moc-so/outputs/<ca>/          method-input.json của P7 (chỉ để so)
  moc-so/v082/<ca>/             method-output-1.json, summary.json của V082 trên obs (chỉ để so)
  nhan/nhan-6-ca.json           ô và tập chấp nhận (chỉ ô chấm đọc)
  cong-cu/so_truong.py          phép so theo trường
  rca_v082.ipynb                notebook
  SHA256SUMS                    sha256 mọi file trên
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SRC = Path('D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src')
CA_NGUON = Path('D:/RCA-archive/T-080/ca/obs-rca')
WHEELS = Path('D:/RCA-archive/T-080/wheels')
CAU_HINH = REPO / 'results/T-064/bien-the/V082-V066+H8a/cau-hinh.json'
DAP_AN = REPO / 'results/T-064/dap-an-dev3.json'
NOTEBOOK = REPO / 'results/T-080/rca_v082.ipynb'
SO_TRUONG = REPO / 'results/T-080/so_truong.py'

# Mã ca → ô và chế độ, theo sổ T-079 (results/T-079/kiem/tien-do-1.out, results/T-079/simplerca/a-ket-qua.jsonl;
# SPEC T-080 mục Đầu vào). Chỉ dùng cho file nhãn, không đưa vào phương pháp.
CA = {'6bb6cab2': ('REDIS-BOOK', 'b'), '5d554d05': ('EVENT-DB-LAT', 'b'), '6f3d3659': ('CPU-BOOK-2', 'b'),
      '59bb0a34': ('PAUSE-PAYMENT', 'a'), 'ead7e419': ('PAUSE-PAYMENT', 'b'), '4622d5ce': ('BINH-THUONG', 'a')}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for k in iter(lambda: f.read(1 << 20), b''):
            h.update(k)
    return h.hexdigest()


def chep(a, b):
    b.parent.mkdir(parents=True, exist_ok=True)
    if a.stat().st_size > 10 * 2**20:  # file dữ liệu lớn (chỉ đọc): liên kết cứng, không tốn đĩa
        try:
            os.link(a, b)
            return
        except OSError:
            pass
    shutil.copy2(a, b)  # file nhỏ (mã, cấu hình): chép thật, sửa nguồn sau này không đổi gói


def nhan():
    d = json.loads(DAP_AN.read_text(encoding='utf-8'))
    loi = {o['o']: o for o in d['o_loi']}
    out = {'nguon': {'dap_an': 'results/T-064/dap-an-dev3.json', 'sha256_dap_an': sha(DAP_AN),
                     'o_cua_ca': 'sổ T-079 (results/T-079/kiem/tien-do-1.out; results/T-079/simplerca/a-ket-qua.jsonl)'},
           'ca': {}}
    for ca, (o, cd) in CA.items():
        if o in loi:
            out['ca'][ca] = {'o': o, 'che_do': cd, 'co_loi': True, 'tap_chap_nhan': loi[o]['tap_chap_nhan'],
                             'goc': loi[o]['root']}
        else:
            assert o in {x['o'] for x in d['o_khong_loi']}, o
            out['ca'][ca] = {'o': o, 'che_do': cd, 'co_loi': False, 'tap_chap_nhan': []}
    return out


def dung(dich):
    if dich.exists():
        raise SystemExit(f'thư mục đích đã có: {dich}')
    for p in sorted(SRC.rglob('*.py')):
        rel = p.relative_to(SRC)
        if 'tests' in rel.parts or '__pycache__' in rel.parts:
            continue
        chep(p, dich / 'src' / rel)
    for p in sorted(WHEELS.glob('*.whl')):
        chep(p, dich / 'wheels' / p.name)
    chep(CAU_HINH, dich / 'cau-hinh' / 'V082-V066+H8a.json')
    chep(CA_NGUON / 'm1-p7-config.json', dich / 'cau-hinh' / 'm1-p7-config.json')
    for ca in CA:
        for p in sorted((CA_NGUON / 'cases' / ca).iterdir()):
            chep(p, dich / 'ca' / 'cases' / ca / p.name)
        chep(CA_NGUON / 'bo-sung' / ca / 'prometheus-bo-sung.json', dich / 'ca' / 'bo-sung' / ca / 'prometheus-bo-sung.json')
        chep(CA_NGUON / 'outputs' / ca / 'method-input.json', dich / 'moc-so' / 'outputs' / ca / 'method-input.json')
        for ten in ('method-output-1.json', 'summary.json'):
            chep(CA_NGUON / 'v082' / ca / ten, dich / 'moc-so' / 'v082' / ca / ten)
    (dich / 'nhan').mkdir(parents=True)
    (dich / 'nhan' / 'nhan-6-ca.json').write_text(json.dumps(nhan(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    chep(SO_TRUONG, dich / 'cong-cu' / 'so_truong.py')
    if NOTEBOOK.exists():
        shutil.copy2(NOTEBOOK, dich / 'rca_v082.ipynb')
    dong = [f'{sha(p)}  {p.relative_to(dich).as_posix()}' for p in sorted(dich.rglob('*')) if p.is_file()]
    (dich / 'SHA256SUMS').write_text('\n'.join(dong) + '\n', encoding='utf-8')
    return len(dong)


def cap_nhat_notebook(dich):
    """Thay notebook trong gói đã dựng bằng bản mới và ghi lại dòng của nó trong SHA256SUMS (dữ liệu giữ nguyên)."""
    shutil.copy2(NOTEBOOK, dich / 'rca_v082.ipynb')
    moi = f"{sha(dich / 'rca_v082.ipynb')}  rca_v082.ipynb"
    dong = [moi if d.endswith('  rca_v082.ipynb') else d
            for d in (dich / 'SHA256SUMS').read_text(encoding='utf-8').splitlines() if d.strip()]
    if moi not in dong:
        dong.append(moi)
    (dich / 'SHA256SUMS').write_text('\n'.join(dong) + '\n', encoding='utf-8')


def nen(dich, zip_ra):
    if zip_ra.exists():
        raise SystemExit(f'file zip đã có: {zip_ra}')
    with zipfile.ZipFile(zip_ra, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in sorted(dich.rglob('*')):
            if p.is_file():
                z.write(p, (Path(dich.name) / p.relative_to(dich)).as_posix())


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    ap = argparse.ArgumentParser()
    ap.add_argument('--dich', required=True)
    ap.add_argument('--zip')
    ap.add_argument('--chi-notebook', action='store_true', help='gói đã có: chỉ thay notebook')
    a = ap.parse_args()
    if a.chi_notebook:
        cap_nhat_notebook(Path(a.dich))
        print(f'đã thay notebook trong {a.dich}')
    else:
        n = dung(Path(a.dich))
        print(f'{n} file, SHA256SUMS ghi xong: {a.dich}')
    if a.zip:
        nen(Path(a.dich), Path(a.zip))
        print(f'zip: {a.zip} ({Path(a.zip).stat().st_size / 2**20:.1f} MB)')

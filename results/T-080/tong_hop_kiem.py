# -*- coding: utf-8 -*-
"""T-080: gom kết quả các lượt chạy thử (bước 4, 5) và thông tin gói zip vào results/T-080/kiem/. Chỉ đọc lượt chạy.

  python -B tong_hop_kiem.py --luot <tên>=<thư mục ra>[|ghi chú] ... --zip D:/RCA-archive/T-080/rca-v082.zip --goi <thư mục gói>

Ghi:
  kiem/so-truong-laptop.json   mỗi lượt: chay-thu.json (thời gian từng ô, lỗi), ket-qua.json (so theo trường 6 ca, RAM), ghi chú
  kiem/dong-goi.json           kích thước, sha256 zip; số file và sha256 của SHA256SUMS trong gói
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

DAY = Path(__file__).resolve().parent


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for k in iter(lambda: f.read(1 << 22), b''):
            h.update(k)
    return h.hexdigest()


def doc(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def main():
    sys.dont_write_bytecode = True
    ap = argparse.ArgumentParser()
    ap.add_argument('--luot', action='append', required=True)
    ap.add_argument('--zip', required=True)
    ap.add_argument('--goi', required=True)
    a = ap.parse_args()
    ra = {'tieu_chi': 'tương đương theo trường (so_truong.py, ngưỡng tương đối 1e-9); trùng byte chỉ báo', 'luot': {}}
    for muc in a.luot:
        ten, phan = muc.split('=', 1)
        thu_muc, _, ghi = phan.partition('|')
        d = Path(thu_muc)
        ct = doc(d / 'chay-thu.json')
        kq = doc(d / 'ket-qua.json') if (d / 'ket-qua.json').exists() else None
        ra['luot'][ten] = {'thu_muc': d.as_posix(), 'ghi_chu': ghi or None, 'chay_thu': ct, 'ket_qua': kq,
                           'dat': bool(kq and kq.get('dat_6') and ct['loi'] is None and ct['o_da_chay'] == ct['so_o_ma'])}
    (DAY / 'kiem').mkdir(exist_ok=True)
    (DAY / 'kiem' / 'so-truong-laptop.json').write_text(json.dumps(ra, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    z, g = Path(a.zip), Path(a.goi)
    dg = {'zip': z.as_posix(), 'zip_bytes': z.stat().st_size, 'zip_sha256': sha(z),
          'goi': g.as_posix(), 'so_file_SHA256SUMS': sum(1 for d in (g / 'SHA256SUMS').read_text(encoding='utf-8').splitlines() if d.strip()),
          'sha256_SHA256SUMS': sha(g / 'SHA256SUMS'), 'sha256_notebook': sha(g / 'rca_v082.ipynb'),
          'notebook_khop_repo': sha(g / 'rca_v082.ipynb') == sha(DAY / 'rca_v082.ipynb')}
    (DAY / 'kiem' / 'dong-goi.json').write_text(json.dumps(dg, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps({k: v['dat'] for k, v in ra['luot'].items()}, ensure_ascii=False), json.dumps(dg, ensure_ascii=False))


if __name__ == '__main__':
    main()

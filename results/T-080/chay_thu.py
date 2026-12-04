# -*- coding: utf-8 -*-
"""T-080: chạy thử mọi ô mã của notebook ngoài Jupyter (bước 4/5 của SPEC), lưu hình và nhật ký từng ô.

  python -B chay_thu.py --goi <thư mục gói> --ra <thư mục ra> [--notebook <ipynb>]

- Đặt RCA_GOI, RCA_RA cho notebook; matplotlib chạy nền Agg; mỗi lần plt.show() lưu hình vào <ra>/hinh/.
- Ghi <ra>/chay-thu.json: thời gian từng ô, số hình, lỗi (nếu có). Notebook tự ghi <ra>/ket-qua.json.
- Mặc định chạy notebook nằm trong gói (đúng bản sẽ tải lên Kaggle).
"""
import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path


class Te:
    def __init__(self, *dich):
        self.dich = dich

    def write(self, s):
        for d in self.dich:
            d.write(s)
        return len(s)

    def flush(self):
        for d in self.dich:
            d.flush()


def main():
    sys.dont_write_bytecode = True
    ap = argparse.ArgumentParser()
    ap.add_argument('--goi', required=True)
    ap.add_argument('--ra', required=True)
    ap.add_argument('--notebook')
    a = ap.parse_args()
    goi, ra = Path(a.goi).resolve(), Path(a.ra).resolve()
    if ra.exists() and any(ra.iterdir()):
        raise SystemExit(f'thư mục ra đã có dữ liệu: {ra}')
    (ra / 'hinh').mkdir(parents=True, exist_ok=True)
    nb = json.loads(Path(a.notebook or goi / 'rca_v082.ipynb').read_text(encoding='utf-8'))
    os.environ['RCA_GOI'], os.environ['RCA_RA'] = str(goi), str(ra)
    os.environ['MPLBACKEND'] = 'Agg'
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    dem = {'o': None, 'hinh': 0}

    def show(*_a, **_k):
        for so in plt.get_fignums():
            dem['hinh'] += 1
            plt.figure(so).savefig(ra / 'hinh' / f"o{dem['o']:02d}-{dem['hinh']:02d}.png", dpi=90, bbox_inches='tight')
        plt.close('all')

    plt.show = show
    nhat_ky = open(ra / 'nhat-ky.txt', 'w', encoding='utf-8')
    goc_out = sys.stdout
    ns = {'__name__': '__main__'}
    bang, loi = [], None
    t_bat_dau = time.monotonic()
    for i, c in enumerate(nb['cells']):
        if c['cell_type'] != 'code':
            continue
        dem['o'] = i
        h0 = dem['hinh']
        sys.stdout = Te(goc_out, nhat_ky)
        print(f'\n===== ô {i} =====')
        t0 = time.monotonic()
        try:
            exec(compile(''.join(c['source']), f'<ô {i}>', 'exec'), ns)
            show()
        except BaseException:
            loi = {'o': i, 'vet': traceback.format_exc()}
            print(loi['vet'])
        finally:
            sys.stdout = goc_out
        bang.append({'o': i, 'giay': round(time.monotonic() - t0, 1), 'so_hinh': dem['hinh'] - h0})
        if loi:
            break
    nhat_ky.close()
    tom = {'notebook': str(a.notebook or goi / 'rca_v082.ipynb'), 'goi': str(goi), 'tong_giay': round(time.monotonic() - t_bat_dau, 1),
           'so_o_ma': sum(1 for c in nb['cells'] if c['cell_type'] == 'code'), 'o_da_chay': len(bang),
           'tong_hinh': dem['hinh'], 'loi': loi, 'o': bang}
    (ra / 'chay-thu.json').write_text(json.dumps(tom, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in tom.items() if k != 'o'}, ensure_ascii=False))
    return 1 if loi else 0


if __name__ == '__main__':
    sys.exit(main())

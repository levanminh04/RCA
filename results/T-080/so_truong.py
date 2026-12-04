# -*- coding: utf-8 -*-
"""T-080: so hai bản JSON theo tiêu chí "tương đương theo trường" (SPEC bản 4, mục Kiểm đúng đắn).

Cách so (khai trước khi chạy):
- Duyệt đệ quy toàn cây. Mọi lá không phải số thực (chuỗi, bool, null, số nguyên), mọi khóa của dict,
  độ dài và thứ tự của list đều phải bằng nhau: lệch là "lệch rời rạc". Cách này chặt hơn danh sách trường
  rời rạc trong SPEC (status, verdict, kênh có cờ, F_raw/F_I/lop, inherited_by, tầng, blocks, thứ tự
  entity_ranking, chú thích H5/H8) vì phủ mọi trường.
- Lá số thực (float ở cả hai bên): sai số tương đối |a-b| / max(|a|, |b|) phải <= NGUONG (1e-9).
  Hai giá trị cùng 0 coi là bằng. NaN/inf phải trùng y hệt.
- Khác kiểu (vd. int một bên, float bên kia) là lệch rời rạc.
- Trùng byte (sha256) báo riêng, không bắt buộc.

Dùng như thư viện (notebook) hoặc dòng lệnh:
  python -B so_truong.py <file_a> <file_b> [--ra ket-qua.json]
"""
import hashlib
import json
import math
import sys

NGUONG = 1e-9
TOI_DA_LIET_KE = 200  # giới hạn số con trỏ ghi ra; số đếm vẫn đủ


def _ct(ct, k):
    return ct + '/' + str(k).replace('~', '~0').replace('/', '~1')


def so_sanh(a, b, nguong=NGUONG):
    """→ dict: dat, so_lech_roi_rac, so_lech_so_thuc (vượt ngưỡng), so_so_thuc_khac (mọi số thực khác nhau),
    sai_so_tuong_doi_lon_nhat, cac con trỏ mẫu."""
    kq = {'lech_roi_rac': [], 'so_thuc_khac': [], 'so_lech_roi_rac': 0, 'so_so_thuc_khac': 0,
          'so_lech_so_thuc': 0, 'sai_so_tuong_doi_lon_nhat': 0.0, 'so_la': 0}
    ngan = [(a, b, '')]
    while ngan:
        x, y, ct = ngan.pop()
        if isinstance(x, dict) and isinstance(y, dict):
            kx, ky = set(x), set(y)
            for k in kx ^ ky:
                kq['so_lech_roi_rac'] += 1
                if len(kq['lech_roi_rac']) < TOI_DA_LIET_KE:
                    kq['lech_roi_rac'].append({'con_tro': _ct(ct, k), 'ly_do': 'khoa chi co o ' + ('a' if k in kx else 'b')})
            for k in kx & ky:
                ngan.append((x[k], y[k], _ct(ct, k)))
            continue
        if isinstance(x, list) and isinstance(y, list):
            if len(x) != len(y):
                kq['so_lech_roi_rac'] += 1
                if len(kq['lech_roi_rac']) < TOI_DA_LIET_KE:
                    kq['lech_roi_rac'].append({'con_tro': ct, 'ly_do': f'do dai {len(x)} != {len(y)}'})
            for i in range(min(len(x), len(y))):
                ngan.append((x[i], y[i], _ct(ct, i)))
            continue
        kq['so_la'] += 1
        if type(x) is float and type(y) is float:
            if x == y or (math.isnan(x) and math.isnan(y)):
                continue
            if math.isinf(x) or math.isinf(y) or math.isnan(x) or math.isnan(y):
                rel = math.inf
            else:
                rel = abs(x - y) / max(abs(x), abs(y))
            kq['so_so_thuc_khac'] += 1
            kq['sai_so_tuong_doi_lon_nhat'] = max(kq['sai_so_tuong_doi_lon_nhat'], rel)
            if rel > nguong:
                kq['so_lech_so_thuc'] += 1
            if len(kq['so_thuc_khac']) < TOI_DA_LIET_KE:
                kq['so_thuc_khac'].append({'con_tro': ct, 'a': x, 'b': y, 'tuong_doi': rel})
            continue
        if type(x) is not type(y) or x != y:
            kq['so_lech_roi_rac'] += 1
            if len(kq['lech_roi_rac']) < TOI_DA_LIET_KE:
                kq['lech_roi_rac'].append({'con_tro': ct, 'a': repr(x)[:120], 'b': repr(y)[:120]})
    kq['dat'] = kq['so_lech_roi_rac'] == 0 and kq['so_lech_so_thuc'] == 0
    kq['nguong'] = nguong
    return kq


def so_byte(byte_a, byte_b):
    ha, hb = hashlib.sha256(byte_a).hexdigest(), hashlib.sha256(byte_b).hexdigest()
    return {'sha256_a': ha, 'sha256_b': hb, 'trung_byte': ha == hb}


def so_file(duong_a, duong_b, nguong=NGUONG):
    with open(duong_a, 'rb') as f:
        ba = f.read()
    with open(duong_b, 'rb') as f:
        bb = f.read()
    kq = so_sanh(json.loads(ba), json.loads(bb), nguong)
    kq.update(so_byte(ba, bb))
    return kq


if __name__ == '__main__':
    a, b = sys.argv[1], sys.argv[2]
    kq = so_file(a, b)
    if '--ra' in sys.argv:
        with open(sys.argv[sys.argv.index('--ra') + 1], 'w', encoding='utf-8') as f:
            json.dump(kq, f, ensure_ascii=False, indent=1)
    tom = {k: kq[k] for k in ('dat', 'trung_byte', 'so_lech_roi_rac', 'so_so_thuc_khac', 'so_lech_so_thuc',
                              'sai_so_tuong_doi_lon_nhat', 'so_la')}
    print(json.dumps(tom, ensure_ascii=False))
    sys.exit(0 if kq['dat'] else 1)

"""T-080 bước 1: đối chiếu summary.json V082 của 6 ca (chỉ đọc). Ghi kiem/buoc1.json.
Chạy: python -B -I kiem_buoc1.py <goc-12/src> <thư mục obs-rca> <cau-hinh V082> <ra json>"""
import hashlib, json, sys
from pathlib import Path

GOC, CA, CH, OUT = map(Path, sys.argv[1:5])
sys.path.insert(0, str(GOC))
import m1_ft.chay as ft

CAC = ['6bb6cab2', '5d554d05', '6f3d3659', 'ead7e419', '59bb0a34', '4622d5ce']
ma = ft.sha_ma_nguon()
ch = ft.sha_cau_hinh(json.loads(CH.read_text(encoding='utf-8')))
kq = {'ma_nguon_sha256': ma, 'cau_hinh_sha256': ch, 'ca': {}}
for c in CAC:
    s = json.loads((CA / 'v082' / c / 'summary.json').read_text(encoding='utf-8'))
    o1 = hashlib.sha256((CA / 'v082' / c / 'method-output-1.json').read_bytes()).hexdigest()
    o2 = hashlib.sha256((CA / 'v082' / c / 'method-output-2.json').read_bytes()).hexdigest()
    h8 = s.get('h8_adapter')
    r = {'trung_sha': s.get('trung_sha'), 'ma_khop': s.get('ma_nguon_sha256') == ma,
         'cau_hinh_khop': s.get('cau_hinh_sha256') == ch,
         'output_khop': s.get('output_sha256') == [o1, o2], 'co_h8_adapter': h8 is not None,
         'doi_goi': None if h8 is None else h8.get('doi_goi'), 'doi_t': s.get('doi_t'),
         'status': s.get('status'), 'verdict': s.get('verdict'), 'nhom_hang_1': s.get('nhom_hang_1'),
         'ban': s.get('ban')}
    r['dat'] = bool(r['trung_sha'] and r['ma_khop'] and r['cau_hinh_khop'] and r['output_khop'] and r['co_h8_adapter'])
    kq['ca'][c] = r
kq['dat_6'] = all(v['dat'] for v in kq['ca'].values())
kq['can_file_tho'] = [c for c, v in kq['ca'].items() if v['doi_goi'] or v['doi_t']]
OUT.write_text(json.dumps(kq, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps(kq, ensure_ascii=False, indent=1))

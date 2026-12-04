"""T-080 bước 2: soát dữ liệu nhạy cảm trên các file của 6 ca (chỉ đọc).
Chạy: python -B -I soat_du_lieu.py <thư mục obs-rca> <ra json>
Không in giá trị đầy đủ: mọi ví dụ đều che (giữ 2 ký tự đầu/cuối)."""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

GOC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
MAU = {
    'ipv4': re.compile(r'(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\d.])'),
    'ipv6': re.compile(r'(?<![\w:])(?:[0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(?![\w:])'),
    'email': re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+'),
    'jwt': re.compile(r'eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{4,}'),
    'url_tham_so': re.compile(r'(?:https?://)?[A-Za-z0-9._~/:-]*\?[A-Za-z0-9._~%-]+=[^\s"\x27\x5c]*'),
    'ten_mien': re.compile(r'(?<![\w.-])[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.(?:com|net|org|io|vn|cloud|internal|local|oraclevcn|amazonaws)(?![\w-])', re.I),
    'uuid': re.compile(r'(?<![0-9a-fA-F-])[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}(?![0-9a-fA-F-])'),
    'khoa_nhay_cam': re.compile(r'"[^"]{0,40}(?:authorization|bearer|password|passwd|secret|api[_-]?key|token|cookie|session[_-]?id|user[_-]?id|userid|email|phone|username|enduser)[^"]{0,40}"\s*:', re.I),
}

def che(v):
    v = str(v)
    return v if len(v) <= 4 else v[:2] + '*' * min(len(v) - 4, 8) + v[-2:]

def hop_le_ipv6(v):
    return v.count(':') >= 3 and ('::' in v or re.search(r'[a-fA-F]', v)) and not re.fullmatch(r'[\d:]+', v)

kq = {'thu_muc': str(GOC), 'file': {}, 'tong': {}}
tong = defaultdict(Counter)
for f in sorted(p for p in GOC.rglob('*.json') if p.is_file()):
    rel = f.relative_to(GOC).as_posix()
    s = f.read_text(encoding='utf-8', errors='replace')
    ghi = {}
    for ten, rx in MAU.items():
        gt = Counter()
        vd = []
        for m in rx.finditer(s):
            v = m.group(0)
            if ten == 'ipv6' and not hop_le_ipv6(v):
                continue
            gt[v] += 1
            if len(vd) < 3 and gt[v] == 1:
                a, b = max(0, m.start() - 50), min(len(s), m.end() + 20)
                ctx = s[a:m.start()] + '«' + che(v) + '»' + s[m.end():b]
                for r2 in MAU.values():
                    ctx = r2.sub(lambda x: che(x.group(0)) if '«' not in x.group(0) else x.group(0), ctx)
                vd.append(ctx.replace('\n', ' '))
        if gt:
            ghi[ten] = {'so_lan': sum(gt.values()), 'so_gia_tri': len(gt), 'vi_du_che': vd}
            tong[ten].update(gt)
    kq['file'][rel] = ghi
loai = lambda rel: rel.split('/')[0] + '/' + rel.split('/')[-1]
theo_loai = defaultdict(lambda: defaultdict(lambda: {'so_lan': 0, 'so_file': 0}))
for rel, ghi in kq['file'].items():
    for ten, g in ghi.items():
        x = theo_loai[loai(rel)][ten]; x['so_lan'] += g['so_lan']; x['so_file'] += 1
kq['theo_loai_file'] = {k: dict(v) for k, v in theo_loai.items()}
kq['tong'] = {ten: {'so_lan': sum(c.values()), 'so_gia_tri': len(c),
                    'gia_tri_che_pho_bien': [[che(v), n] for v, n in c.most_common(15)]} for ten, c in tong.items()}
OUT.write_text(json.dumps(kq, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps({'tong': kq['tong'], 'theo_loai_file': kq['theo_loai_file']}, ensure_ascii=False, indent=1))

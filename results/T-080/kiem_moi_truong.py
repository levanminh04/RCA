"""T-080 bước 0: kiểm môi trường T-080-nb (chỉ đọc). Ghi kiem/moi-truong.json."""
import json, sys, platform, importlib.metadata as md
from pathlib import Path

GOC = Path(sys.argv[1])          # D:/RCA-archive/exp-obs/m1ft-inputs/goc-12/src
FREEZE = Path(sys.argv[2])       # results/T-044/freeze-m1.txt
OUT = Path(sys.argv[3])
MONG = 'b0f79a4d'

ghim = dict(l.strip().split('==') for l in FREEZE.read_text(encoding='utf-8').splitlines() if '==' in l)
can = ['numpy', 'scipy', 'pandas', 'networkx', 'drain3', 'cachetools', 'jsonpickle']
ban = {g: md.version(g) for g in can}
lech = {g: (ban[g], ghim[g]) for g in can if ban[g] != ghim[g]}

sys.path.insert(0, str(GOC))
import m1_ft.chay as ch
import m1.chuoi, m1.e3, m1.hop_dong  # chuỗi nhập drain3, p3
sha = ch.sha_ma_nguon()
kq = {'python': sys.version, 'may': platform.machine(), 'ban': ban, 'matplotlib': md.version('matplotlib'),
      'lech_freeze': lech, 'm1_ft_chay': ch.__file__, 'p3': sys.modules['p3'].__file__ if 'p3' in sys.modules else None,
      'ma_nguon_sha256': sha, 'khop_hash': sha.startswith(MONG), 'dat': not lech and sha.startswith(MONG)}
OUT.write_text(json.dumps(kq, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(json.dumps(kq, ensure_ascii=False, indent=1))

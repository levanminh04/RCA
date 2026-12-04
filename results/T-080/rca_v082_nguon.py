# %% [markdown]
# # Chẩn đoán nguyên nhân gốc trên FlashTicket — luồng phương pháp chốt (lõi P7 + V082), đi từ dữ liệu thô
#
# **Notebook này làm gì.** Chạy lại đúng bản phương pháp đã chốt trên 6 ca đã thu của hệ thống FlashTicket, bắt đầu
# từ **gói ca thô** (trace, log, metric) chứ không phải từ đầu vào đã dựng sẵn. Mỗi bước có hình vẽ từ số liệu trung gian thật.
#
# **FlashTicket** là hệ bán vé gồm nhiều dịch vụ (api-gateway, booking, event, payment, ticket, user, keycloak…) cùng
# cơ sở dữ liệu, Redis (`cache`), RabbitMQ (`broker`). Mỗi ca là một đợt chạy tải; ở ca có lỗi, một thành phần bị tiêm lỗi
# (chậm, đốt CPU, tạm dừng…). Phương pháp phải tự tìm thành phần gốc **mà không biết lỗi tiêm** — nhãn chỉ được đọc ở ô chấm cuối mục B.
#
# **Phương pháp** (gọi là M1): lõi P7 gồm E1 (thời gian tự thân của span), E2 (bằng chứng trên cạnh gọi), cổng thống kê G3
# + điểm z, E5 (dùng đồ thị gọi để tách "tự sinh" và "kế thừa"), xếp hạng E6a. Bản chốt **V082** thêm ba thành phần:
# H5-liveness (dịch vụ "chết im"), H8-san (sàn thời lượng span 1 ms), H8-adapter (chuẩn hóa nhãn metric).
#
# **Nguồn trong repo nghiên cứu:** SPEC `tasks/T-080-notebook-v082/SPEC.md`; cấu hình `results/T-064/bien-the/V082-V066+H8a/cau-hinh.json`;
# hồ sơ chọn V082 `results/T-064/ho-so-chon.md`; sổ đợt thu `results/T-079/`.
#
# **Cách chạy trên Kaggle:** thêm dataset chứa gói `rca-v082` vào notebook (Add Input), rồi *Run All*. Không cần Internet.

# %% [markdown]
# ## 0. Chuẩn bị: tìm gói, cài 3 thư viện từ gói, kiểm phiên bản và mã nguồn

# %%
import os, sys, json, time, glob, hashlib, platform, subprocess, math, gc
from pathlib import Path
from collections import Counter, defaultdict
sys.dont_write_bytecode = True


def tim_goi():
    """Thư mục gói: biến môi trường RCA_GOI (chạy thử trên máy), hoặc tìm trong /kaggle/input."""
    if os.environ.get('RCA_GOI'):
        return Path(os.environ['RCA_GOI'])
    for p in sorted(glob.glob('/kaggle/input/**/SHA256SUMS', recursive=True)):
        q = Path(p).parent
        if (q / 'src' / 'm1_ft').is_dir() and (q / 'ca' / 'cases').is_dir():
            return q
    raise SystemExit('Không tìm thấy gói rca-v082: hãy Add Input dataset chứa gói.')


GOI = tim_goi()
RA = Path(os.environ.get('RCA_RA', '/kaggle/working/ra'))
RA.mkdir(parents=True, exist_ok=True)
print('Gói:', GOI)
print('Ghi kết quả vào:', RA)

# drain3 + cachetools + jsonpickle: cài từ wheels/ của gói vào thư mục riêng (không cần Internet, không đổi thư viện của Kaggle)
import tempfile
TV = Path(tempfile.mkdtemp(prefix='rca_thu_vien_'))  # thư mục tạm, không lẫn vào kết quả
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--no-index', '--no-deps', '--disable-pip-version-check',
                '--target', str(TV)] + sorted(str(p) for p in (GOI / 'wheels').glob('*.whl')), check=True)
sys.path.insert(0, str(TV))
sys.path.insert(0, str(GOI / 'src'))
sys.path.insert(0, str(GOI / 'cong-cu'))

import importlib.metadata as md
GHIM = {'numpy': '1.26.4', 'scipy': '1.14.1', 'pandas': '2.2.3', 'networkx': '2.5', 'drain3': '0.9.11',
        'cachetools': '4.2.1', 'jsonpickle': '1.5.1'}  # results/T-044/freeze-m1.txt
import numpy as np, matplotlib
import matplotlib.pyplot as plt
import drain3, cachetools, jsonpickle
ban_tv = {}
for g in GHIM:
    try:
        ban_tv[g] = md.version(g)
    except md.PackageNotFoundError:
        ban_tv[g] = getattr(sys.modules.get(g), '__version__', '?')
print('Python', platform.python_version(), platform.machine())
for g, v in ban_tv.items():
    print(f'  {g:11s} {v:10s}', '' if v == GHIM[g] else f'(bản ghim {GHIM[g]} — khác; so theo trường ở mục B sẽ cho biết có ảnh hưởng không)')

import m1_ft.chay as ft
from m1_ft import doi_moc
from m1 import span as m1_span
import so_truong
MA_NGUON = ft.sha_ma_nguon()
print('Hash mã nguồn m1 + m1_ft:', MA_NGUON[:16], '…', 'ĐÚNG bản ghim' if MA_NGUON.startswith('b0f79a4d') else 'SAI — DỪNG')
assert MA_NGUON.startswith('b0f79a4d'), 'mã nguồn khác bản đã chạy'

CAU_HINH = json.loads((GOI / 'cau-hinh' / 'V082-V066+H8a.json').read_text(encoding='utf-8'))
P7 = json.loads((GOI / 'cau-hinh' / 'm1-p7-config.json').read_text(encoding='utf-8'))
BAN = 'V082-V066+H8a'
print('Cấu hình V082:', json.dumps(CAU_HINH, ensure_ascii=False))
print('Hash cấu hình:', ft.sha_cau_hinh(CAU_HINH)[:16], '…')

# %%
# Kiểm toàn vẹn gói: sha256 mọi file so với SHA256SUMS (dữ liệu thô khoảng 2,9 GB, mất cỡ chục giây)
t0 = time.monotonic()
loi_goi = []
dong = (GOI / 'SHA256SUMS').read_text(encoding='utf-8').split('\n')
for d in dong:
    if not d.strip():
        continue
    h, ten = d.split('  ', 1)
    if ten == 'rca_v082.ipynb' or ten.startswith('nhan/'):
        continue  # notebook có thể đã sửa khi tải lên; file nhãn chỉ mở ở ô chấm (ô đó tự kiểm hash)
    p = GOI / ten
    s = hashlib.sha256()
    with open(p, 'rb') as f:
        for k in iter(lambda: f.read(1 << 22), b''):
            s.update(k)
    if s.hexdigest() != h:
        loi_goi.append(ten)
print(f'Kiểm {len([d for d in dong if d.strip()])} file trong {time.monotonic() - t0:.0f} s; lệch: {loi_goi or "không"}')
assert not loi_goi

# %%
# Hàm dùng chung: đọc JSON, đo RAM, tô cửa sổ N/A trên trục thời gian
NS = 10 ** 9
CAC_CA = ['6bb6cab2', '5d554d05', '6f3d3659', 'ead7e419', '59bb0a34', '4622d5ce']
CA_CHINH = '6bb6cab2'
plt.rcParams.update({'figure.dpi': 110, 'axes.grid': True, 'grid.alpha': 0.3, 'font.size': 9})
MAU_LOP = {'tu_sinh': '#d62728', 'ke_thua': '#fdae6b', 'binh_thuong': '#c7c7c7'}  # lớp thực thể = tầng 1 / 2 / 3


def doc(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def ram_dinh_mb():
    """RAM đỉnh của tiến trình (MB)."""
    if platform.system() == 'Windows':
        import ctypes
        from ctypes import wintypes as w

        class PMC(ctypes.Structure):
            _fields_ = [('cb', w.DWORD), ('PageFaultCount', w.DWORD), ('PeakWorkingSetSize', ctypes.c_size_t),
                        ('WorkingSetSize', ctypes.c_size_t), ('QuotaPeakPagedPoolUsage', ctypes.c_size_t),
                        ('QuotaPagedPoolUsage', ctypes.c_size_t), ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t),
                        ('QuotaNonPagedPoolUsage', ctypes.c_size_t), ('PagefileUsage', ctypes.c_size_t),
                        ('PeakPagefileUsage', ctypes.c_size_t)]
        p = PMC()
        p.cb = ctypes.sizeof(PMC)
        k32 = ctypes.WinDLL('kernel32')
        k32.GetCurrentProcess.restype = w.HANDLE
        k32.K32GetProcessMemoryInfo.argtypes = [w.HANDLE, ctypes.POINTER(PMC), w.DWORD]
        k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(p), p.cb)
        return p.PeakWorkingSetSize / 2 ** 20
    import resource
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


def to_cua_so(ax, t, don_vi=1.0, nhan=True):
    """Tô cửa sổ N = [t−300 s, t) và A = [t, t+300 s); trục x tính bằng giây tương đối với t."""
    ax.axvspan(-300, 0, color='#1f77b4', alpha=0.07, lw=0)
    ax.axvspan(0, 300, color='#d62728', alpha=0.07, lw=0)
    ax.axvline(0, color='k', lw=1, ls='--')
    if nhan:
        y = ax.get_ylim()[1]
        ax.text(-150, y, 'N (nền)', ha='center', va='bottom', fontsize=8, color='#1f77b4')
        ax.text(150, y, 'A (bất thường)', ha='center', va='bottom', fontsize=8, color='#d62728')


# %% [markdown]
# ### Sơ đồ luồng
# Mỗi khối dưới đây là một bước của mục A. Mũi tên là dữ liệu đi qua.

# %%
fig, ax = plt.subplots(figsize=(12, 2.6))
ax.axis('off')
khoi = ['Gói ca thô\n(trace OTLP, log OTLP,\nmetric Prometheus)', 'Adapter\n→ đầu vào phương pháp\n(span, log, metric, t)',
        'Đơn vị chấm\nE1 tự thân, E2 cạnh,\nmetric, log', 'Cổng G3\n+ điểm z\n(N so với A)', 'Cờ + lớp\nlan ngược / xuôi /\nkhông lan',
        'Đồ thị gọi\n+ E5\n(tự sinh / kế thừa)', 'Xếp hạng E6a\n+ H5, H8\n→ kết luận']
for i, k in enumerate(khoi):
    x = i * 1.0
    ax.add_patch(plt.Rectangle((x, 0), 0.84, 1, fc='#eef3fb' if i else '#fdeee0', ec='#4a6fa5'))
    ax.text(x + 0.42, 0.5, k, ha='center', va='center', fontsize=8)
    if i:
        ax.annotate('', xy=(x, 0.5), xytext=(x - 0.16, 0.5), arrowprops=dict(arrowstyle='->', color='#4a6fa5'))
    ax.text(x + 0.42, 1.08, f'A{i}', ha='center', fontsize=8, color='#4a6fa5')
ax.set_xlim(-0.05, 7)
ax.set_ylim(-0.1, 1.25)
plt.show()

# %% [markdown]
# ## A. Đi từng bước trên ca chính `6bb6cab2`
#
# Ca này thuộc đợt thu trực tuyến (chế độ b): hệ thống cảnh báo phát hiện bất thường và lấy mốc `t` lúc cảnh báo.
# Gói ca giữ dữ liệu quanh `t`; phương pháp chỉ dùng hai cửa sổ 5 phút: **N** = [t−300 s, t) làm nền và **A** = [t, t+300 s).
#
# ### A0. Dữ liệu thô
#
# **Nguồn:** trace và log do OpenTelemetry Collector ghi ra (bản chụp *Collector capture*, dạng OTLP JSON, mỗi dòng
# một lô xuất); metric truy vấn từ Prometheus. Bước xuất gói từ hệ thống đang chạy không chạy được trên Kaggle;
# notebook bắt đầu từ gói đã xuất. `manifest.json` ghi hash từng file và nguồn.

# %%
CASE = GOI / 'ca' / 'cases' / CA_CHINH
man = doc(CASE / 'manifest.json')
t_ca = doc(CASE / 'request.json')['t']
print('Mốc t =', t_ca, time.strftime('(%Y-%m-%d %H:%M:%S UTC)', time.gmtime(t_ca)))
print('Cửa sổ gói (giây):', man['pack_window_seconds'], '→ rộng', man['pack_window_seconds'][1] - man['pack_window_seconds'][0], 's')
print('Cửa sổ phương pháp:', man['method_window_seconds'])
print('Số lô:', man['counts'])
print('Nguồn trace/log:', Counter(str(Path(s['path']).parent) for s in man['source_prefixes']))
print()
print(f"{'file':22s} {'MB':>9s}")
for ten, f in man['files'].items():
    print(f"{ten:22s} {f['bytes'] / 2**20:9.1f}")

# %%
# Một span và một bản ghi log thô (OTLP), cắt bớt thuộc tính cho gọn
with open(CASE / 'raw-traces.jsonl', encoding='utf-8') as f:
    lo = json.loads(f.readline())
rs = lo['resourceSpans'][0]
sp = rs['scopeSpans'][0]['spans'][0]
ten_dv = {a['key']: list(a['value'].values())[0] for a in rs['resource']['attributes']}
print('resource: service.name =', ten_dv.get('service.name'), '| host.id =', ten_dv.get('host.id'))
print('span thô:', json.dumps({k: v for k, v in sp.items() if k != 'attributes'}, ensure_ascii=False))
print('  thuộc tính:', [a['key'] for a in sp.get('attributes', [])])
with open(CASE / 'raw-logs.jsonl', encoding='utf-8') as f:
    lo = json.loads(f.readline())
rl = lo['resourceLogs'][0]
lr = rl['scopeLogs'][0]['logRecords'][0]
print('log thô: service =', {a['key']: list(a['value'].values())[0] for a in rl['resource']['attributes']}.get('service.name'))
print('  ', json.dumps({k: (str(v)[:160]) for k, v in lr.items() if k != 'attributes'}, ensure_ascii=False))

# %%
# Đếm span và dòng log thô theo dịch vụ, mỗi ô 10 giây, trên toàn cửa sổ gói (một lượt đọc file thô)
def dem_tho(duong, khoa_tai_nguyen, khoa_pham_vi, khoa_ban_ghi, truong_tg):
    dem = defaultdict(Counter)
    with open(duong, encoding='utf-8') as f:
        for dong in f:
            lo = json.loads(dong)
            for r in lo.get(khoa_tai_nguyen, []):
                sv = next((list(a['value'].values())[0] for a in r['resource'].get('attributes', [])
                           if a['key'] == 'service.name'), '?')
                for sc in r.get(khoa_pham_vi, []):
                    for b in sc.get(khoa_ban_ghi, []):
                        tg = int(b.get(truong_tg) or b.get('observedTimeUnixNano') or 0)
                        dem[sv][(tg // NS - t_ca) // 10 * 10] += 1
    return dem


t0 = time.monotonic()
dem_span = dem_tho(CASE / 'raw-traces.jsonl', 'resourceSpans', 'scopeSpans', 'spans', 'startTimeUnixNano')
dem_log = dem_tho(CASE / 'raw-logs.jsonl', 'resourceLogs', 'scopeLogs', 'logRecords', 'timeUnixNano')
print(f'Đọc trace + log thô: {time.monotonic() - t0:.0f} s; tổng span {sum(sum(c.values()) for c in dem_span.values()):,}; '
      f'tổng dòng log {sum(sum(c.values()) for c in dem_log.values()):,}')

fig, axs = plt.subplots(1, 2, figsize=(13, 4))
for ax, dem, ten in ((axs[0], dem_span, 'span / 10 s'), (axs[1], dem_log, 'dòng log / 10 s')):
    lw = man['pack_window_seconds'][0] - t_ca, man['pack_window_seconds'][1] - t_ca
    for sv in sorted(dem, key=lambda s: -sum(dem[s].values()))[:9]:
        xs = sorted(x for x in dem[sv] if lw[0] <= x <= lw[1])
        ax.plot(xs, [dem[sv][x] for x in xs], lw=1, label=sv)
    ax.set_yscale('log')
    ax.set_xlabel('giây so với t')
    ax.set_title(f'Dữ liệu thô: {ten}, theo service.name')
    to_cua_so(ax, t_ca)
axs[1].legend(fontsize=7, loc='lower left', ncol=2)
plt.tight_layout()
plt.show()

# %%
# Metric thô từ Prometheus: mỗi kênh là một truy vấn, mỗi chuỗi có nhãn service/container và các cặp (thời điểm, giá trị)
goi_metric = doc(CASE / 'prometheus.json')
print('Kênh metric:', [(b['channel'], len(b['result'])) for b in goi_metric])
fig, axs = plt.subplots(1, 3, figsize=(14, 3.6))
for ax, kenh in zip(axs, ['latency-50', 'error', 'cpu']):
    b = next(x for x in goi_metric if x['channel'] == kenh)
    for r in b['result']:
        ten = r['metric'].get('service_name') or r['metric'].get('job') or r['metric'].get('container_name', '?')
        xs = [float(v[0]) - t_ca for v in r['values']]
        ys = [float(v[1]) for v in r['values']]
        ax.plot(xs, ys, lw=1, label=ten)
    ax.set_title(f'metric thô: {kenh}')
    ax.set_xlabel('giây so với t')
    to_cua_so(ax, t_ca)
axs[0].legend(fontsize=6)
plt.tight_layout()
plt.show()

# %% [markdown]
# ### A1. Adapter: từ gói thô tới đầu vào phương pháp
#
# `m1_ft.doi_moc.dung_dau_vao` (cùng đường với `chay_ca.py --dung-lai-dau-vao`):
# kiểm hash từng file theo `manifest.json`; `m1.adapter_flashticket.adapt` đọc OTLP, giữ span/log trong [t−300 s, t+300 s),
# gán mỗi span/log/chuỗi metric cho một thực thể của inventory; ghép tham số khóa P7. Trước đó H8-adapter thử chuẩn hóa
# gói metric; nếu gói không đổi, đầu vào giống hệt bản P7.
#
# Kiểm: đầu vào dựng được so với `method-input.json` mà P7 đã dựng trên máy thu (tiêu chí tương đương theo trường, SPEC mục Kiểm đúng đắn).

# %%
def dung_dau_vao_tu_tho(ca):
    case = GOI / 'ca' / 'cases' / ca
    t = doc(case / 'request.json')['t']
    bundles = doc(case / 'prometheus.json')
    inv = doc(case / 'inventory.json')
    tf = [tp for tp in ft.tao_thanh_phan(CAU_HINH) if hasattr(tp, 'bien_doi_goi_ghim')]  # H8-adapter
    m = bundles
    for tp in tf:
        m = tp.bien_doi_goi_ghim(m, inv)
    h8a = {'doi_goi': ft.canonical(m) != ft.canonical(bundles), 'chan_doan': [tp.cd['goi_ghim'] for tp in tf]}
    bd = None
    if h8a['doi_goi']:
        def bd(b, i):
            for tp in tf:
                b = tp.bien_doi_goi_ghim(b, i)
            return b
    t0 = time.monotonic()
    inputs, cd, ser = doi_moc.dung_dau_vao(case, ca, t, P7, bd)
    cd['giay'] = round(time.monotonic() - t0, 1)
    return inputs, cd, ser, h8a, bundles


def so_dau_vao(ca, ser):
    luu = (GOI / 'moc-so' / 'outputs' / ca / 'method-input.json').read_bytes()
    kq = so_truong.so_sanh(json.loads(ser), json.loads(luu))
    kq.update(so_truong.so_byte((ser + '\n').encode(), luu))
    return kq


inputs, cd_adapter, ser, h8a, bundles = dung_dau_vao_tu_tho(CA_CHINH)
so_mi = so_dau_vao(CA_CHINH, ser)
del ser
spans, metrics, logs, inventory, aliases, t_m1, params = inputs
print(f"Adapter: {cd_adapter['giay']} s; H8-adapter đổi gói metric: {h8a['doi_goi']}")
print(json.dumps(cd_adapter['adapter'], ensure_ascii=False))
print('Nguồn không phủ trọn cửa sổ:', cd_adapter['nguon_khong_phu_tron'] or 'không')
print(f"So với method-input của P7: tương đương theo trường = {so_mi['dat']}, trùng byte = {so_mi['trung_byte']}, "
      f"lệch rời rạc {so_mi['so_lech_roi_rac']}, số thực khác {so_mi['so_so_thuc_khac']}")
print('Tham số khóa P7 (một phần):', {k: params[k] for k in ('bat_tat', 'che_do', 'nhanh_z')})

# %%
# Hình dạng đầu vào: số span theo thực thể trong cửa sổ, và một trace mẫu dạng thác
he = 1000  # start_us → ns
owner_bin = defaultdict(Counter)
for s in spans:
    owner_bin[aliases.get(s['owner'], s['owner'])][(s['start_us'] * he // NS - t_m1) // 10 * 10] += 1
log_bin = defaultdict(Counter)
for r in logs:
    log_bin[r['entity']][(int(r['timestamp']) // NS - t_m1) // 10 * 10] += 1

fig, axs = plt.subplots(1, 2, figsize=(14, 4.2), gridspec_kw={'width_ratios': [1.3, 1]})
ten_tt = sorted(owner_bin, key=lambda e: -sum(owner_bin[e].values()))
xs = list(range(-300, 300, 10))
M = np.array([[owner_bin[e][x] for x in xs] for e in ten_tt], dtype=float)
im = axs[0].imshow(np.log10(M + 1), aspect='auto', cmap='viridis', extent=[-300, 300, len(ten_tt) - 0.5, -0.5])
axs[0].set_yticks(range(len(ten_tt)))
axs[0].set_yticklabels(ten_tt, fontsize=7)
axs[0].axvline(0, color='w', ls='--')
axs[0].set_xlabel('giây so với t')
axs[0].set_title('Span theo thực thể / 10 s (log10)')
plt.colorbar(im, ax=axs[0], fraction=0.03)

# trace mẫu: trong A, 8–25 span, nhiều thực thể nhất (chọn theo hình dạng trace, không theo nhãn)
theo_trace = defaultdict(list)
for s in spans:
    if s['start_us'] * he >= t_m1 * NS:
        theo_trace[s['traceID']].append(s)
ung = [tid for tid, ds in theo_trace.items() if 8 <= len(ds) <= 25]
tid = max(ung, key=lambda k: (len({x['owner'] for x in theo_trace[k]}), len(theo_trace[k]), k))
ds = sorted(theo_trace[tid], key=lambda x: (x['start_us'], -x['duration_us']))
t0s = ds[0]['start_us']
mau_owner = {o: plt.cm.tab20(i % 20) for i, o in enumerate(sorted({x['owner'] for x in ds}))}
for i, s in enumerate(ds):
    axs[1].barh(i, s['duration_us'] / 1000, left=(s['start_us'] - t0s) / 1000, color=mau_owner[s['owner']], height=0.8)
    axs[1].text((s['start_us'] - t0s + s['duration_us']) / 1000, i, ' ' + s['operation'][:38], va='center', fontsize=6)
axs[1].invert_yaxis()
axs[1].set_yticks([])
axs[1].set_xlabel('ms từ đầu trace')
axs[1].set_title(f'Một trace mẫu ({len(ds)} span), màu theo thực thể')
axs[1].legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in mau_owner.values()], labels=list(mau_owner), fontsize=6, loc='lower right')
plt.tight_layout()
plt.show()
print('Log trong cửa sổ theo thực thể:', dict(Counter({e: sum(c.values()) for e, c in log_bin.items()}).most_common()))
print('Số hàng metric:', len(metrics), '| số cột metric:', len({k for r in metrics for k in r if k != 'time'}))

# %% [markdown]
# ### A2. Chạy V082 và xem đơn vị chấm (E1, E2)
#
# **Đơn vị chấm** là một chuỗi giá trị có thể so giữa N và A:
# - `op|<thực thể>|<thao tác>`: thời gian **tự thân** của span (E1 = U: thời lượng span trừ phần hợp các span con).
#   Nhờ vậy span cha không "gánh" độ chậm của con.
# - `canh|a|b` (E2): thời gian trên cạnh gọi a → b, đo ở span "bọc" của a có đúng một con ở b.
# - `metric|…`: chuỗi metric (độ trễ, lỗi, CPU…); `log|…`: số dòng log lỗi.

# %%
them = {'bundles': bundles, 'bundles_bo_sung': doc(GOI / 'ca' / 'bo-sung' / CA_CHINH / 'prometheus-bo-sung.json')['bundles']}


def chay_v082(inputs, them, h8a):
    t0 = time.monotonic()
    rec = ft.chay(inputs, CAU_HINH, ban=BAN, bo_sung=them)
    giay = round(time.monotonic() - t0, 1)
    rec.setdefault('extra', {}).setdefault('m1_ft', {}).setdefault('chu_thich', {}).setdefault('H8-adapter', {})['goi_ghim'] = h8a
    return rec, (ft.canonical(rec) + '\n').encode(), giay


rec, enc, giay_v082 = chay_v082(inputs, them, h8a)
ex = rec['extra']
print(f"V082: {giay_v082} s; status {rec['status']}; verdict {rec['verdict']}")
print('Chẩn đoán span:', rec['diagnostics']['span'])

# Minh họa E1 bằng chính hàm m1.span.chuan_bi trên span của cửa sổ (như m1/chuoi.py làm)
lo_us, hi_us = (t_m1 - 300) * 10 ** 6, (t_m1 + 300) * 10 ** 6
rows = [dict(r, owner=aliases.get(r['owner'], r['owner'])) for r in spans
        if r['start_us'] >= lo_us and r['start_us'] + r['duration_us'] < hi_us]
prep = m1_span.chuan_bi(rows, t=t_m1 * 10 ** 6, tau=1000, tinh_CP=False)
cha = max((s for s in prep['spans'].values() if s['chu'] == 'booking-service' and s['phia'] == 'A' and 2 <= len(s['con']) <= 8),
          key=lambda s: (s['d'] - s['u'], s['khoa']))
fig, axs = plt.subplots(1, 3, figsize=(17, 3.8))
ax = axs[0]
ax.barh(0, cha['d'] / 1000, left=0, color='#9ecae1', label='span cha (toàn bộ)')
for i, k in enumerate(cha['con']):
    c = prep['spans'][k]
    ax.barh(1 + i, (c['end'] - c['start']) / 1000, left=(c['start'] - cha['start']) / 1000, color='#fdae6b')
    ax.text((c['end'] - cha['start']) / 1000, 1 + i, ' ' + c['chu'] + ': ' + c['op'][:30], va='center', fontsize=6)
ax.barh(-1, cha['u'] / 1000, left=0, color='#d62728', label=f"tự thân u = {cha['u'] / 1000:.2f} ms")
ax.invert_yaxis()
ax.set_yticks([-1, 0] + list(range(1, len(cha['con']) + 1)))
ax.set_yticklabels(['tự thân (E1)', 'cha: ' + cha['op'][:28]] + [f'con {i + 1}' for i in range(len(cha['con']))], fontsize=7)
ax.set_xlabel('ms')
ax.set_title(f"E1: thời lượng {cha['d'] / 1000:.2f} ms − hợp phần con = tự thân {cha['u'] / 1000:.2f} ms")
ax.legend(fontsize=7)

dvp = ex['don_vi_phan_vi']
loai = Counter(u['ma'].split('|')[0] for u in dvp)
axs[1].bar(list(loai), list(loai.values()), color='#4a6fa5')
for i, (k, v) in enumerate(loai.items()):
    axs[1].text(i, v, str(v), ha='center', va='bottom')
axs[1].set_title(f'{len(dvp)} đơn vị phân vị (+ {len(rec["worlds"]["P"]["don_vi_dem"])} đơn vị đếm), theo loại')

# Phân bố tự thân U ở N và A của các đơn vị op có cờ hoặc bị H8-san bỏ cờ (mẫu từ m1.span.mau_thao_tac)
mau_op = m1_span.mau_thao_tac(prep, 'U')
xem = [k['don_vi'] for k in ex['kenh_co'] if k['don_vi'].startswith('op|')] + \
      [u['ma'] for u in ex['m1_ft']['chu_thich']['H8-san']['don_vi_bo_co']]
ax = axs[2]
vi_tri, nhan_x = [], []
for i, ma in enumerate(xem[:4]):
    _, chu, op = ma.split('|', 2)
    m = mau_op[(chu, op)]
    bp = ax.boxplot([np.array(m['N']) / 1000, np.array(m['A']) / 1000], positions=[3 * i, 3 * i + 1], widths=0.8,
                    showfliers=False, patch_artist=True)
    for b, c in zip(bp['boxes'], ('#9ecae1', '#fc9272')):
        b.set_facecolor(c)
    nhan_x.append(f'{chu}\n{op[:22]}')
    vi_tri.append(3 * i + 0.5)
ax.set_xticks(vi_tri)
ax.set_xticklabels(nhan_x, fontsize=6)
ax.set_ylabel('tự thân U (ms)')
ax.set_title('N (xanh) và A (đỏ) của đơn vị op có cờ / bị H8-san bỏ cờ')
plt.tight_layout()
plt.show()

# %% [markdown]
# ### A3. Cổng G3 và điểm z
#
# Với mỗi đơn vị, so mẫu của N và A (`m1/e4.py::cham_phan_vi`):
# - **ngưỡng** h = q95(N) + ε·|q95(N)| (ε = 0,05); **tỷ lệ vượt** r_A, r_N = phần mẫu của A, của N lớn hơn h;
# - **p một phía** từ cổng **G3**: hoán vị theo khối thời gian, để tính tự tương quan (mẫu liền nhau không độc lập);
#   khi không đủ khối, G3 lùi về phép tổng hạng chính xác, ghi `G0:chinh_xac` (`m1/cong.py::p_theo_G3`).
#
# Đơn vị có **cờ** khi **p < α = 0,01 và r_A > r_N**. p nhỏ chưa đủ: chuỗi lệch mức nhưng không vượt ngưỡng h nhiều hơn
# ở N thì không có cờ. Độ mạnh của cờ là **điểm z bền vững** s = max(A − trung vị N) / IQR(N) (`m1/e4.py::diem_z`; WHY-71).

# %%
kenh_co = ex['kenh_co']
co_ma = {k['don_vi'] for k in kenh_co}
bo_san = {u['ma'] for u in ex['m1_ft']['chu_thich']['H8-san']['don_vi_bo_co']}
alpha = params['tham_so_E4']['alpha']
fig, axs = plt.subplots(1, 3, figsize=(16, 4.2))
ax = axs[0]
for nhom, mau, nhan in (('khac', '#9e9e9e', 'không cờ'), ('san', '#ff7f0e', 'qua cổng, H8-san bỏ cờ (vượt TB < 1 ms)'), ('co', '#d62728', 'có cờ')):
    for cach, mk in (('G3', 'o'), ('G0', 'x')):
        ds = [u for u in dvp if u.get('p_len') is not None and str(u.get('cach_cong_len')).startswith(cach)
              and ('co' if u['ma'] in co_ma else 'san' if u['ma'] in bo_san else 'khac') == nhom]
        if ds:
            ax.scatter([u['r_len_A'] - u['r_len_N'] for u in ds], [-math.log10(max(u['p_len'], 1e-13)) for u in ds],
                       c=mau, marker=mk, s=16 if nhom == 'khac' else 40, label=f'{nhan}, p theo {cach} ({len(ds)})', zorder=3 if nhom != 'khac' else 2)
ax.axhline(-math.log10(alpha), color='k', ls=':', lw=1)
ax.axvline(0, color='k', ls=':', lw=1)
xl, yl = ax.get_xlim(), ax.get_ylim()
ax.add_patch(plt.Rectangle((0, -math.log10(alpha)), xl[1], yl[1] + math.log10(alpha), color='#d62728', alpha=0.06, lw=0))
ax.set_xlim(xl)
ax.set_ylim(yl)
ax.set_xlabel('r_A − r_N (tỷ lệ vượt ngưỡng h ở A trừ ở N)')
ax.set_ylabel('−log10 p (hướng lên)')
ax.set_title(f'{len(dvp)} đơn vị: cờ = góc trên phải (p < α và r_A > r_N)')
ax.legend(fontsize=6, loc='upper left')

ax = axs[1]
ten_k = [f"{k['thuc_the']}\n{k['don_vi'].split('|', 2)[-1][:28]}" for k in kenh_co]
ax.barh(ten_k, [k['s'] for k in kenh_co], color=['#d62728' if k['F_I'] else '#ff9896' for k in kenh_co])
ax.set_xscale('log')
ax.invert_yaxis()
ax.set_xlabel('điểm z s (log)')
ax.set_title('Các kênh có cờ và điểm z')

# chuỗi metric của kênh mạnh nhất, N so với A
k0 = max(kenh_co, key=lambda k: k['s'])
cot = k0['don_vi'].split('|', 1)[1] if k0['don_vi'].startswith('metric|') else None
ax = axs[2]
if cot:
    diem = [((r['time'] // NS) - t_m1, r[cot]) for r in metrics if cot in r and r[cot] is not None]
    xN = [v for x, v in diem if -300 <= x < 0]
    ax.plot([x for x, _ in diem], [v for _, v in diem], '.-', ms=3, lw=0.8)
    med, q1, q3 = np.median(xN), np.percentile(xN, 25), np.percentile(xN, 75)
    ax.axhline(med, color='#1f77b4', lw=1, label=f'trung vị N = {med:.3g}')
    ax.axhspan(q1, q3, color='#1f77b4', alpha=0.15, label='IQR của N')
    ax.set_xlim(-300, 300)
    to_cua_so(ax, t_m1)
    ax.set_title(f"{cot}: s = {k0['s']:.1f}")
    ax.legend(fontsize=7)
    ax.set_xlabel('giây so với t')
plt.tight_layout()
plt.show()
p_nho = [u for u in dvp if u.get('p_len') is not None and u['p_len'] < alpha]
print(f"{len(p_nho)} đơn vị có p < α; trong đó {sum(1 for u in p_nho if u['r_len_A'] <= u['r_len_N'])} có r_A ≤ r_N nên không có cờ.")
print(f"{sum(1 for u in dvp if u.get('F_raw_len'))} đơn vị phân vị còn cờ hướng lên; H8-san bỏ cờ của:", sorted(bo_san))

# %% [markdown]
# ### A4. Cờ và lớp kênh
#
# Mỗi kênh có cờ được gán **lớp** theo loại tín hiệu và hướng:
# - **lan ngược** (độ trễ, lỗi): bất thường ở bên được gọi có thể làm bên gọi cũng bất thường;
# - **lan xuôi**: ảnh hưởng đi theo chiều gọi;
# - **không lan**: tín hiệu chỉ thuộc chính thực thể đó (thời gian tự thân, CPU…).
#
# Lớp quyết định E5 có được dùng cạnh để "giải thích" kênh này bằng thực thể khác hay không.

# %%
def ve_co_lop(ax, rec, tieu_de):
    kc = rec['extra']['kenh_co']
    tt = sorted({k['thuc_the'] for k in kc}, key=lambda e: -max(k['s'] for k in kc if k['thuc_the'] == e))
    dv = sorted({k['don_vi'].split('|')[0] + '|' + k['ten'][:26] for k in kc})
    M = np.full((len(tt), len(dv)), np.nan)
    lop = {}
    for k in kc:
        i, j = tt.index(k['thuc_the']), dv.index(k['don_vi'].split('|')[0] + '|' + k['ten'][:26])
        M[i, j] = np.log10(max(k['s'], 1e-3))
        lop[(i, j)] = {'lan_nguoc': 'ngược', 'lan_xuoi': 'xuôi', 'khong_lan': 'không'}.get(k['lop'], k['lop']) + ('' if k['F_I'] else '\n(kế thừa)')
    im = ax.imshow(M, cmap='Reds', aspect='auto')
    for (i, j), s in lop.items():
        ax.text(j, i, s, ha='center', va='center', fontsize=6, color='w' if M[i, j] > 0.6 * np.nanmax(M) else 'k')
    ax.set_yticks(range(len(tt)))
    ax.set_yticklabels(tt, fontsize=7)
    ax.set_xticks(range(len(dv)))
    ax.set_xticklabels(dv, rotation=35, ha='right', fontsize=6)
    ax.set_title(tieu_de)
    return im


fig, ax = plt.subplots(figsize=(8, 2.8))
im = ve_co_lop(ax, rec, 'Thực thể × kênh có cờ: màu = log10 s, chữ = lớp')
plt.colorbar(im, ax=ax, fraction=0.03)
plt.tight_layout()
plt.show()
print('Lớp thực thể:', {k: v for k, v in rec['classes'].items() if v != 'binh_thuong'}, '(còn lại: bình thường)')

# %% [markdown]
# ### A5. Đồ thị gọi và E5 (tự sinh / kế thừa)
#
# **Nút:** các thực thể quan sát được (`sets.observed_entities`). **Cạnh:** cặp (chủ span cha → chủ span con) khác nhau, thấy trong trace của N ∪ A
# (`m1/span.py::canh_goi`). **E5 dùng cạnh để tính:** một kênh lan ngược có cờ ở a được coi là **kế thừa** nếu a gọi
# (trực tiếp hoặc theo đường) tới b và b có kênh có cờ giải thích được nó; kênh kế thừa có `F_I = 0` và không đẩy a lên đầu.
# Thực thể còn kênh `F_I = 1` là **tự sinh** (quy tắc đầy đủ, gồm lan xuôi và nhóm vòng: `m1/e5.py`).
#
# Cách vẽ (tự bố trí, không giống Grafana): thực thể có cạnh nằm trên vòng tròn, api-gateway ở đỉnh; thực thể không có cạnh
# span (cơ sở dữ liệu, Redis, broker… chỉ có metric/log, vì span của truy vấn DB thuộc về dịch vụ gọi) nằm ở hàng dưới.

# %%
def bo_tri(nut, canh):
    co_canh = sorted({e for c in canh for e in c} & set(nut), key=lambda e: (e != 'api-gateway', e))
    pos = {}
    for i, e in enumerate(co_canh):
        g = math.pi / 2 - 2 * math.pi * i / len(co_canh)
        pos[e] = (0.5 + 0.42 * math.cos(g), 0.62 + 0.42 * math.sin(g))
    con = sorted(set(nut) - set(co_canh))
    for i, e in enumerate(con):
        pos[e] = ((i + 0.5) / max(len(con), 1), -0.07 - 0.08 * (i % 2))  # so le để nhãn không đè nhau
    return pos


def ve_do_thi(ax, rec, tieu_de):
    nut = rec['sets']['observed_entities']
    canh = [tuple(c) for c in rec['extra']['canh']]
    pos = bo_tri(nut, canh)
    ke = defaultdict(list)
    for x in rec['inherited_by']:
        if x.get('trang_thai') == 'ap_dung':
            d = x['duong']
            for a, b in zip(d, d[1:]):
                ke[(a, b)].append(x['kenh'])
    e2 = {tuple(u['ma'].split('|')[1:3]): u for u in rec['extra']['don_vi_phan_vi'] if u['ma'].startswith('canh|')}
    co_e2 = {tuple(k['don_vi'].split('|')[1:3]) for k in rec['extra']['kenh_co'] if k['don_vi'].startswith('canh|')}
    for a, b in canh:
        if a in pos and b in pos:
            dac = (a, b) in ke
            mau = '#ff7f0e' if dac else '#d62728' if (a, b) in co_e2 else '#1f77b4' if (a, b) in e2 else '#9e9e9e'
            ax.annotate('', xy=pos[b], xytext=pos[a], arrowprops=dict(
                arrowstyle='-|>', color=mau, lw=2.2 if dac or (a, b) in co_e2 else 1.4 if (a, b) in e2 else 0.8,
                ls='-' if dac or (a, b) not in e2 else '--',
                shrinkA=10, shrinkB=10, mutation_scale=12, connectionstyle='arc3,rad=0.12'))
    co = defaultdict(float)
    for k in rec['extra']['kenh_co']:
        co[k['thuc_the']] = max(co[k['thuc_the']], k['s'])
    top = {r['entity'] for r in rec['entity_ranking'] if r['tie_group'] == 0}
    for e, (x, y) in pos.items():
        ax.scatter(x, y, s=260 if e in co else 140, c=MAU_LOP.get(rec['classes'].get(e), '#c7c7c7'),
                   edgecolors='k' if e in top else 'none', linewidths=2.5, zorder=3)
        dx, dy = (x - 0.5, y - 0.62) if y > 0 else (0, -1)
        r = math.hypot(dx, dy) or 1
        ax.text(x + 0.06 * dx / r, y + 0.06 * dy / r, e + (' ★' if e in top else ''), ha='center', va='center',
                fontsize=6.5, fontweight='bold' if e in top else 'normal')
    ax.axhline(0.0, color='#dddddd', lw=0.6)
    ax.text(0.0, 0.01, 'không có cạnh span (chỉ metric/log)', fontsize=6, color='#777777', va='bottom')
    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.27, 1.12)
    ax.axis('off')
    ax.set_title(tieu_de, fontsize=9)
    return ke


fig, ax = plt.subplots(figsize=(10, 7.5))
ke = ve_do_thi(ax, rec, f'Ca {CA_CHINH}: đồ thị gọi ({len(ex["canh"])} cạnh). Đỏ = tự sinh, cam nhạt = chỉ có cờ kế thừa, xám = bình thường,\n'
                        f'nút to = có cờ, viền đen + ★ = nhóm hạng 1; cạnh: cam = đường kế thừa E5, xanh đứt = có đơn vị E2, đỏ = E2 có cờ, xám = chỉ quan hệ gọi')
plt.show()
print('Cạnh quan sát:', ex['canh'])
print('Cạnh có đơn vị E2:', sorted(u['ma'] for u in dvp if u['ma'].startswith('canh|')))
print('Kế thừa E5 áp dụng:', [(x['thuc_the'], x['kenh'], '←', x['giai_thich'][0]) for x in rec['inherited_by']
                               if x.get('trang_thai') == 'ap_dung'] or 'không có ở ca này (xem ca 5d554d05 ở mục B)')

# %% [markdown]
# ### A6. Xếp hạng E6a, H5, H8 và kết luận
#
# **Tầng:** tầng 1 = có kênh `F_I = 1`; tầng 2 = chỉ có cờ kế thừa; tầng 3 = không cờ. Trong tầng, sắp theo khóa
# (max s, max m của T4c, số kênh, Σs) (`m1/xep_hang.py`). Các thực thể cùng khóa là một **nhóm hòa**.
# **H5-liveness:** dịch vụ "chết im" (live-down kéo dài ≥ 60 s trước t) thì không có span/log để có cờ; H5 đặt nó lên
# trên tầng 1 (hình ở mục B, ca 59bb0a34, tô màu cam).
# **H8-san:** với đơn vị span có cờ, tính độ vượt trung bình của các mẫu A trên ngưỡng h; nhỏ hơn 1 ms thì bỏ cờ
# (độ dịch dưới hạt lập lịch CPU, `m1_ft/thanh_phan/h8_san.py`). **H8-adapter:** chuẩn hóa nhãn runtime của metric.

# %%
def ve_xep_hang(ax, rec, tieu_de, n=8):
    er = rec['entity_ranking'][:n]
    ten = [f"{r['entity']}  (nhóm hạng {r['tie_group'] + 1})" for r in er]
    # key[0] = 3 − tầng; H5 đặt dịch vụ chết im lên trên tầng 1 với khóa [key[0] của hạng đầu + 1, 0, …] (m1_ft/thanh_phan/h4_h5.py)
    tang = [round(3 - r['key'][0]) for r in er]
    mau = {0: '#ff7f0e', 1: '#d62728', 2: '#ff9896', 3: '#c7c7c7'}
    ax.barh(ten, [max(r['key'][1], 1e-2) for r in er], color=[mau.get(t, '#ff7f0e') for t in tang])
    for i, (r, t) in enumerate(zip(er, tang)):
        nhan = ' H5: chết im, đặt trên tầng 1' if t < 1 else f" tầng {t}, max s={r['key'][1]:.3g}, số kênh={r['key'][3]}"
        ax.text(max(r['key'][1], 1e-2), i, nhan, va='center', fontsize=6.5)
    ax.set_xscale('log')
    ax.invert_yaxis()
    ax.set_title(tieu_de, fontsize=9)


def ve_live_down(ax, ca, tieu_de):
    t_ = doc(GOI / 'ca' / 'cases' / ca / 'request.json')['t']
    g = doc(GOI / 'ca' / 'bo-sung' / ca / 'prometheus-bo-sung.json')
    cim = REC_H5.get(ca, {})
    for r in next(b for b in g['bundles'] if b['channel'] == 'live-down')['result']:
        ten = r['metric'].get('http_url', '?').split('//')[-1]  # chuỗi kiểm tra sống gắn nhãn theo URL được kiểm
        ys = [float(v[1]) for v in r['values']]
        ax.step([float(v[0]) - t_ for v in r['values']], ys, where='post', lw=2 if max(ys) > 0 else 0.8, label=ten)
    for ten, v in cim.items():
        ax.axvspan(v['tu'] - t_, v['den'] - t_, color='orange', alpha=0.2, label=f'{ten}: chết im ({v["so_mau"]} mẫu)')
    ax.axvline(0, color='k', ls='--', lw=1)
    ax.set_title(tieu_de)
    ax.set_xlabel('giây so với t')
    ax.set_ylim(-0.1, 1.15)
    ax.legend(fontsize=5.5, loc='center left')


REC_H5 = {CA_CHINH: ex['m1_ft']['chu_thich']['H5-liveness']['chet_im']['thanh_phan']}
fig, axs = plt.subplots(1, 2, figsize=(15, 3.4))
ve_xep_hang(axs[0], rec, f"Ca {CA_CHINH}: xếp hạng (verdict {rec['verdict']})")
ve_live_down(axs[1], CA_CHINH, f'Ca {CA_CHINH}: live-down (1 = đầu dò không nhận phản hồi); H5 dùng chuỗi này')
plt.tight_layout()
plt.show()
ct = ex['m1_ft']['chu_thich']
print('H5 chết im:', ct['H5-liveness']['chet_im']['thanh_phan'] or 'không có dịch vụ nào')
print('H8-san bỏ cờ (độ vượt trung bình, µs):', [(u['ma'], round(u['vuot_tb'], 1)) for u in ct['H8-san']['don_vi_bo_co']])
print('H8-adapter:', ct['H8-adapter']['goi_ghim'])
print('Kết luận:', rec['verdict'], '→ nhóm hạng 1:', [r['entity'] for r in rec['entity_ranking'] if r['tie_group'] == 0])

# %%
# Kiểm: đầu ra V082 chạy ở đây so với bản đã chạy trên máy thu (method-output-1.json)
def so_dau_ra(ca, enc):
    luu = (GOI / 'moc-so' / 'v082' / ca / 'method-output-1.json').read_bytes()
    kq = so_truong.so_sanh(json.loads(enc), json.loads(luu))
    kq.update(so_truong.so_byte(enc, luu))
    return kq


so_out = so_dau_ra(CA_CHINH, enc)
print(f"Đầu ra V082 so với bản lưu: tương đương theo trường = {so_out['dat']}, trùng byte = {so_out['trung_byte']}, "
      f"lệch rời rạc {so_out['so_lech_roi_rac']}, số thực khác {so_out['so_so_thuc_khac']}, "
      f"sai số tương đối lớn nhất {so_out['sai_so_tuong_doi_lon_nhat']:.2e}")
del inputs, spans, metrics, logs, rows, prep, them, bundles
gc.collect()

# %% [markdown]
# ## B. Cả pipeline trên 6 ca, từ gói thô
#
# Mỗi ca: dựng đầu vào từ gói thô → so với `method-input` của P7 → chạy V082 → so với đầu ra đã lưu.
# Tiêu chí (khai trước khi chạy): mọi trường rời rạc bằng nhau; số thực lệch tương đối ≤ 1e-9; trùng byte chỉ báo.

# %%
KET_QUA = {'may': {'python': platform.python_version(), 'he': platform.platform(), 'cpu': platform.machine(),
                   'thu_vien': ban_tv}, 'ma_nguon_sha256': MA_NGUON, 'ca': {}}
REC = {}
for ca in CAC_CA:
    inputs, cd, ser, h8a, bundles = dung_dau_vao_tu_tho(ca)
    smi = so_dau_vao(ca, ser)
    del ser
    them = {'bundles': bundles, 'bundles_bo_sung': doc(GOI / 'ca' / 'bo-sung' / ca / 'prometheus-bo-sung.json')['bundles']}
    r, enc, g = chay_v082(inputs, them, h8a)
    so = so_dau_ra(ca, enc)
    REC[ca] = r
    gon = lambda k: {x: k[x] for x in ('dat', 'trung_byte', 'so_lech_roi_rac', 'so_so_thuc_khac', 'so_lech_so_thuc',
                                        'sai_so_tuong_doi_lon_nhat')} | {'lech_roi_rac_mau': k['lech_roi_rac'][:10]}
    KET_QUA['ca'][ca] = {'giay_adapter': cd['giay'], 'giay_v082': g, 'adapter': cd['adapter'], 'h8a_doi_goi': h8a['doi_goi'],
                         'method_input': gon(smi), 'dau_ra_v082': gon(so), 'verdict': r['verdict'],
                         'nhom_hang_1': [x['entity'] for x in r['entity_ranking'] if x['tie_group'] == 0]}
    print(f"{ca}: adapter {cd['giay']:5.1f} s, V082 {g:5.1f} s | method-input tương đương {smi['dat']} (byte {smi['trung_byte']}) | "
          f"đầu ra tương đương {so['dat']} (byte {so['trung_byte']}, số thực khác {so['so_so_thuc_khac']}) | hạng 1 {KET_QUA['ca'][ca]['nhom_hang_1']}")
    del inputs, bundles, them, enc
    gc.collect()
KET_QUA['ram_dinh_mb'] = round(ram_dinh_mb())
KET_QUA['dat_6'] = all(v['method_input']['dat'] and v['dau_ra_v082']['dat'] for v in KET_QUA['ca'].values())
print('RAM đỉnh:', KET_QUA['ram_dinh_mb'], 'MB | 6/6 tương đương theo trường (đầu vào và đầu ra):', KET_QUA['dat_6'])

# %%
# Bảng so theo trường và thời gian chạy
fig, axs = plt.subplots(1, 2, figsize=(14, 3.4))
ca_l = list(KET_QUA['ca'])
ga = [KET_QUA['ca'][c]['giay_adapter'] for c in ca_l]
gv = [KET_QUA['ca'][c]['giay_v082'] for c in ca_l]
axs[0].bar(ca_l, ga, label='adapter')
axs[0].bar(ca_l, gv, bottom=ga, label='V082')
axs[0].set_ylabel('giây')
axs[0].set_title('Thời gian mỗi ca (đồng hồ thực; máy ngủ giữa chừng làm số tăng)')
axs[0].legend()
axs[1].axis('off')
bang = [[c, 'có' if v['method_input']['dat'] else 'KHÔNG', 'có' if v['method_input']['trung_byte'] else 'không',
         'có' if v['dau_ra_v082']['dat'] else 'KHÔNG', str(v['dau_ra_v082']['so_so_thuc_khac']),
         f"{v['dau_ra_v082']['sai_so_tuong_doi_lon_nhat']:.1e}", ', '.join(v['nhom_hang_1'])] for c, v in KET_QUA['ca'].items()]
tb = axs[1].table(cellText=bang, colLabels=['ca', 'đầu vào\ntương đương', 'đầu vào\ntrùng byte', 'đầu ra\ntương đương',
                                            'số thực\nkhác', 'sai số\nlớn nhất', 'hạng 1'], loc='center', fontsize=7)
tb.auto_set_font_size(False)
tb.set_fontsize(7)
tb.scale(1, 1.5)
plt.tight_layout()
plt.show()

# %%
# Đồ thị gọi của 6 ca (cùng cách vẽ như A5)
fig, axs = plt.subplots(3, 2, figsize=(15, 21))
for ax, ca in zip(axs.flat, CAC_CA):
    ve_do_thi(ax, REC[ca], f"{ca}: verdict {REC[ca]['verdict']}, kế thừa áp dụng "
                           f"{sum(1 for x in REC[ca]['inherited_by'] if x.get('trang_thai') == 'ap_dung')}")
plt.tight_layout()
plt.show()

# %%
# Ví dụ E5 có kế thừa (5d554d05) và H5 có tác dụng (59bb0a34)
r5 = REC['5d554d05']
print('5d554d05 — kênh kế thừa (thực thể, kênh, giải thích bởi, đường):')
for x in r5['inherited_by']:
    if x.get('trang_thai') == 'ap_dung':
        print('  ', x['thuc_the'], x['kenh'], '←', x['giai_thich'][0], '/', x['giai_thich'][1], x['duong'],
              f"(s trước E5 = {x['diem_truoc_E5']:.3g})")
r59 = REC['59bb0a34']
for ca in CAC_CA:
    REC_H5[ca] = REC[ca]['extra']['m1_ft']['chu_thich']['H5-liveness']['chet_im']['thanh_phan']
print('59bb0a34 — H5 chết im:', REC_H5['59bb0a34'])
fig, axs = plt.subplots(1, 2, figsize=(15, 3.6))
ve_live_down(axs[0], '59bb0a34', '59bb0a34: live-down; vùng cam = khoảng H5 coi là chết im')
ve_xep_hang(axs[1], r59, f"59bb0a34: xếp hạng sau H5 (verdict {r59['verdict']})")
plt.tight_layout()
plt.show()

# %% [markdown]
# ### Chấm điểm — **ô duy nhất đọc nhãn**
#
# Nhãn: ô tiêm lỗi của từng ca (sổ đợt thu T-079) và **tập chấp nhận** của ô (`results/T-064/dap-an-dev3.json`).
# Ca đúng khi nhóm hạng 1 có thực thể thuộc tập chấp nhận. Ca không lỗi: kết luận đúng phải là không tìm thấy nguyên nhân.

# %%
f_nhan = GOI / 'nhan' / 'nhan-6-ca.json'
h_nhan = next(d.split('  ')[0] for d in (GOI / 'SHA256SUMS').read_text(encoding='utf-8').splitlines() if d.endswith('  nhan/nhan-6-ca.json'))
assert hashlib.sha256(f_nhan.read_bytes()).hexdigest() == h_nhan, 'file nhãn lệch SHA256SUMS'
NHAN = doc(f_nhan)['ca']
bang = []
for ca in CAC_CA:
    n, r = NHAN[ca], REC[ca]
    h1 = [x['entity'] for x in r['entity_ranking'] if x['tie_group'] == 0]
    if n['co_loi']:
        nhom = min((x['tie_group'] for x in r['entity_ranking'] if x['entity'] in n['tap_chap_nhan']), default=None)
        dung = nhom == 0
        ghi = f'nhóm hạng của đáp án: {None if nhom is None else nhom + 1}'
    else:
        dung = r['verdict'] != 'CAUSE_FOUND'
        ghi = 'ca không lỗi: báo nhầm' if not dung else 'ca không lỗi: đúng'
    bang.append((ca, n['o'], n['che_do'], ', '.join(n['tap_chap_nhan']) or '—', ', '.join(h1), 'ĐÚNG' if dung else 'SAI', ghi))
    KET_QUA['ca'][ca]['cham'] = {'o': n['o'], 'dung': dung, 'ghi_chu': ghi}
print(f"{'ca':9s} {'ô':14s} {'chế độ':6s} {'tập chấp nhận':26s} {'hạng 1':22s} {'kết quả':7s} ghi chú")
for b in bang:
    print(f'{b[0]:9s} {b[1]:14s} {b[2]:6s} {b[3]:26s} {b[4]:22s} {b[5]:7s} {b[6]}')
(RA / 'ket-qua.json').write_text(json.dumps(KET_QUA, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('Đã ghi', RA / 'ket-qua.json')

# %% [markdown]
# ## C. Giới hạn (đọc trước khi dùng các số trên)
#
# - **6 ca là ca chọn để minh họa** (ca đúng, ca sai, ca không lỗi), không đại diện cho hiệu quả chung.
#   Đợt T-079 có 13 ô (10 ô lỗi, 3 ô không lỗi), mỗi ô một lần: chế độ (a) đúng hạng 1 ở 7/10 ô lỗi; chế độ trực tuyến (b)
#   đúng **4/10** (`results/T-079/bang-theo-o.md`, mục Tổng).
# - **PAUSE-PAYMENT trực tuyến sai** (`ead7e419`): H5 không đánh dấu payment chết im. Cơ chế đã kiểm trên hai ca trực tuyến
#   khác: mốc cảnh báo t̂ đến sau lúc đầu dò liveness báo lỗi, N có mẫu lỗi nên H5 bỏ payment; dời mốc về lúc tiêm thì
#   payment lên hạng 1 (`results/T-078/ket-qua-kiem.md`). Với ca `ead7e419`, đây là ứng viên, chưa kiểm riêng
#   (`results/T-079/bang-theo-o.md`). Cùng ô ở chế độ (a) (`59bb0a34`) thì đúng nhờ H5.
# - **Ca khỏe vẫn bị báo `CAUSE_FOUND`** (`4622d5ce`). Ở đợt T-079, cả 3 ô không lỗi chế độ (a) đều `CAUSE_FOUND`;
#   ở chế độ (b), khâu phát hiện không báo sự cố nên RCA không chạy (`results/T-079/bang-theo-o.md`).
# - **Mỗi ô một lần chạy**: chưa có lặp để đo độ dao động.
# - **V082 được chọn trên tập phát triển** (`results/T-064/ho-so-chon.md`), chưa phải đánh giá độc lập.
# - **Bước xuất gói ca** (trace/log từ Collector capture, metric từ Prometheus) cần hệ thống đang chạy, không chạy trên Kaggle.
# - **Tái lập:** kết quả so với bản chạy trên máy thu (ARM) là số đo ở mục B của chính lần chạy này: tương đương theo
#   trường hay không, trùng byte hay không, sai số số thực lớn nhất. Nếu môi trường dùng thư viện khác bản ghim mà có lệch,
#   lần chạy đó là **bản trình bày có giới hạn, không xác nhận tái lập** trên môi trường ấy.

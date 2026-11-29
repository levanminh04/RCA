#!/usr/bin/env python3
"""Các phép kiểm chỉ đọc cho runbook RCA trực tuyến (T-076 bước 10, `results/T-076/exp-app/runbook-online.md` bản 10).

Viết theo Codex REVIEW-16 (Minh duyệt "Sửa và viết script" 29/11/2026); sửa theo REVIEW-17, REVIEW-18 và REVIEW-19 (Minh duyệt 29/11). Liệt kê thư mục không nuốt lỗi (REVIEW-18 R1): lỗi liệt kê → mã 2. Mọi lệnh con chỉ đọc, in một dòng JSON ra stdout
và trả mã thoát: 0 = đạt/được đi tiếp, 1 = trạng thái chặn đã xác định, 2 = chưa xác minh được (lỗi đọc, thiếu dữ liệu).
Không ghi file, không tạo thư mục, không gọi `inject.py`, không sửa trạng thái của bộ điều phối.

Chạy trên máy qua stdin (không chép file lên máy):
  ssh <máy> 'python3 - <lệnh con> [tham số]' < results/T-076/exp-app/kiem/kiem_demo.py

Lệnh con:
  chup                                   (obs hoặc app) danh tính, StartedAt, RestartCount của mọi container   [A1, sau A4, B14]
  so-chup <truoc.json> <sau.json> <tên,…> (laptop) container mới, mất, đổi ID/StartedAt/RestartCount/trạng thái; các tên bắt buộc có  [B13 bước 1]
  sach                                   (app) can thiệp tồn dư, ba trạng thái từng nguồn                      [B9.6, C5]
  dieu-phoi <OUT> <PID> <G1> [starttime] (obs) tiến trình đúng lượt (cmdline, RCA_ONLINE_OUT, starttime), STOP, offset, ca dang_chay [A7, B9.3, C1]
  tim-test <OUT> <seq>                   (obs) cảnh báo Test A5 trong su-co/*.json (ca mới hoặc ghép)           [A7]
  g1-a2 <G1> <bản>                       (obs) ba tập mã của bộ hiển thị                                        [A2]
  g1-c1b <G1> <bản> <OUT> <a2-base64>    (obs) đối chiếu ba tập "mới trong lần phát" và kê file từng ca         [C1b]
  bo-nhan <OUT> <tu_epoch> <den_epoch>   (obs) tin theo (fingerprint, startsAt, status) ở hai bộ nhận trong cửa sổ [B13 bước 1]
"""
import base64, datetime as dt, hashlib, json, math, os, re, subprocess, sys

PAY = 'flash-ticket-payment-service-payment-service-1'
BOOK = 'flash-ticket-booking-service-booking-service-1'
FAULTS = '/srv/flashticket-rca/faults'
STATE = FAULTS + '/inject-state'
TOXI = 'http://127.0.0.1:8474/proxies'
STOP_CHUNG = '/srv/flashticket-rca/runs/STOP'
BO_NHAN_NHE = '/srv/flashticket-rca/alerts/bo-nhan/webhook.jsonl'


def chay(cmd):
    """Chạy lệnh, trả (mã thoát, stdout, stderr). Lệnh không tồn tại → mã 127."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout, r.stderr
    except FileNotFoundError as e:
        return 127, '', str(e)
    except subprocess.TimeoutExpired:
        return 124, '', 'timeout'


def doc_text(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def doc_json(p):
    return json.loads(doc_text(p))


def liet_ke(thu_muc, tien_to='', duoi=''):
    """Đường dẫn đầy đủ (đã sắp) của các mục trong `thu_muc` có tên bắt đầu `tien_to`, kết thúc `duoi`, bỏ tên bắt đầu bằng '.'
    (như glob). Khác glob: lỗi liệt kê (không tồn tại, thiếu quyền, I/O) được ném ra, không thành danh sách rỗng."""
    with os.scandir(thu_muc) as it:
        ten = [e.name for e in it]
    return sorted(os.path.join(thu_muc, x) for x in ten if not x.startswith('.') and x.startswith(tien_to) and x.endswith(duoi))


def ly_do_liet_ke(ten, e):
    return f'{ten}: thư mục không tồn tại' if isinstance(e, FileNotFoundError) else f'{ten}: không liệt kê được ({repr(e)[:120]})'


def bay_gio():
    return dt.datetime.now(dt.timezone.utc)


def in_ket(kq, ma):
    s = json.dumps(kq, ensure_ascii=False, sort_keys=True) + '\n'
    buf = getattr(sys.stdout, 'buffer', None)
    if buf is not None:  # luôn UTF-8, kể cả bảng điều khiển Windows (so-chup chạy trên laptop)
        buf.write(s.encode('utf-8')); buf.flush()
    else:
        sys.stdout.write(s)
    return ma


def epoch(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()


# ---------------------------------------------------------------- chup / so-chup
def chup(run=chay):
    rc, out, err = run(['docker', 'ps', '-a', '--no-trunc', '--format', '{{.Names}}'])
    if rc != 0:
        return in_ket({'lenh': 'chup', 'ket_luan': 'chua_xac_minh', 'loi': f'docker ps rc={rc} {err[-200:]}'}, 2)
    ds, loi = {}, []
    for ten in sorted(x for x in out.split() if x):
        rc, o, e = run(['docker', 'inspect', ten, '--format',
                        '{{json .Id}} {{json .State.StartedAt}} {{json .RestartCount}} {{json .State.Status}} {{json .Config.Image}}'])
        if rc != 0:
            loi.append({'ten': ten, 'rc': rc}); continue
        cid, st, n, tt, img = [json.loads(x) for x in o.split()]
        ds[ten] = {'id': cid, 'started_at': st, 'restart_count': n, 'status': tt, 'image': img}
    kq = {'lenh': 'chup', 'utc': bay_gio().isoformat(), 'container': ds, 'loi': loi}
    kq['ket_luan'] = 'chua_xac_minh' if loi else 'dat'
    return in_ket(kq, 2 if loi else 0)


def so_chup(truoc, sau, can=()):
    """So hai bản chụp thành công. `can`: tên container bắt buộc có ở cả hai (thành phần quan sát cần xét)."""
    thieu_dau_vao = [x for x, c in (('truoc', truoc), ('sau', sau)) if c.get('ket_luan') != 'dat' or not c.get('container')]
    if thieu_dau_vao:
        return in_ket({'lenh': 'so-chup', 'ket_luan': 'chua_xac_minh', 'loi': f'bản chụp không đạt hoặc rỗng: {thieu_dau_vao}'}, 2)
    a, b = truoc['container'], sau['container']
    thieu_can = sorted(x for x in can if x not in a or x not in b)
    doi = []
    for ten in sorted(set(a) | set(b)):
        if ten not in b:
            doi.append({'ten': ten, 'loai': 'mat'}); continue
        if ten not in a:
            doi.append({'ten': ten, 'loai': 'moi'}); continue
        for k in ('id', 'started_at', 'restart_count', 'status'):
            if a[ten].get(k) != b[ten].get(k):
                doi.append({'ten': ten, 'loai': 'doi_' + k, 'truoc': a[ten].get(k), 'sau': b[ten].get(k)})
        if b[ten].get('status') != 'running' and ten in can:
            doi.append({'ten': ten, 'loai': 'khong_chay_luc_sau', 'sau': b[ten].get('status')})
    kq = {'lenh': 'so-chup', 'truoc_utc': truoc.get('utc'), 'sau_utc': sau.get('utc'), 'can': list(can), 'thieu_can': thieu_can, 'doi': doi,
          'ghi_chu': 'có thay đổi → định vị bằng docker events / log có giờ của đúng container, so với cửa sổ (B13 bước 1); '
                     'đổi trạng thái tự nó chưa chứng minh mất quan sát trong cửa sổ'}
    if thieu_can:
        kq['ket_luan'] = 'chua_xac_minh'; return in_ket(kq, 2)
    kq['ket_luan'] = 'khong_doi' if not doi else 'can_dinh_vi'
    return in_ket(kq, 0 if not doi else 1)


# ---------------------------------------------------------------- sach
def doc_lease(svc, now, run=chay):
    """Ba trạng thái: vang (thư mục đọc được, không có file), doc_duoc (có file, JSON hợp lệ), loi."""
    d = f'{FAULTS}/{svc}/control'
    rc, out, err = run(['sudo', '-n', 'ls', '-A', d])
    if rc != 0:
        return {'trang_thai': 'loi', 'buoc': 'ls', 'rc': rc, 'loi': err[-200:]}
    if 'control.json' not in out.split():
        return {'trang_thai': 'vang'}
    rc, out, err = run(['sudo', '-n', 'cat', d + '/control.json'])
    if rc != 0:
        return {'trang_thai': 'loi', 'buoc': 'cat', 'rc': rc, 'loi': err[-200:]}
    try:
        c = json.loads(out)
        het = dt.datetime.fromisoformat(c['expiresAt'])
        con_hieu_luc = c.get('action') != 'off' and het > now
    except (ValueError, KeyError, TypeError) as e:
        return {'trang_thai': 'loi', 'buoc': 'json', 'loi': repr(e)[:200]}
    return {'trang_thai': 'doc_duoc', 'action': c.get('action'), 'expiresAt': c['expiresAt'], 'con_hieu_luc': con_hieu_luc}


def sach(run=chay, now=None, state_dir=STATE, listdir=os.listdir, access=os.access, isdir=os.path.isdir, read=None):
    now = now or bay_gio()
    read = read or doc_text
    ng, con, loi = {}, [], []
    rc, out, err = run(['docker', 'inspect', PAY, '--format', '{{.State.Paused}}'])
    v = out.strip()
    ng['pause_payment'] = {'rc': rc, 'gia_tri': v}
    if rc != 0 or v not in ('true', 'false'):
        loi.append('pause_payment')
    elif v == 'true':
        con.append('pause_payment')
    rc, out, err = run(['docker', 'exec', BOOK, 'sh', '-c', 'ps -o args'])
    if rc != 0 or not out.strip():
        ng['luong_dot'] = {'rc': rc}; loi.append('luong_dot')
    else:
        n = sum(1 for x in out.splitlines() if x.startswith('sh -c : rcaburn'))
        ng['luong_dot'] = {'rc': rc, 'so': n}
        if n: con.append('luong_dot')
    for svc in ('booking-service', 'event-service'):
        l = doc_lease(svc, now, run); ng['lease_' + svc] = l
        if l['trang_thai'] == 'loi': loi.append('lease_' + svc)
        elif l.get('con_hieu_luc'): con.append('lease_' + svc)
    rc, out, err = run(['curl', '-s', '-f', '-m', '10', TOXI])
    try:
        px = json.loads(out) if rc == 0 else None
        if not isinstance(px, dict): raise ValueError('không phải object')
        co_toxic = {k: [t.get('name') for t in v.get('toxics', [])] for k, v in px.items() if v.get('toxics')}
        ng['toxiproxy'] = {'rc': rc, 'so_proxy': len(px), 'co_toxic': co_toxic}
        if co_toxic: con.append('toxiproxy')
    except (ValueError, AttributeError) as e:
        ng['toxiproxy'] = {'rc': rc, 'loi': repr(e)[:200]}; loi.append('toxiproxy')
    if not isdir(state_dir):
        ng['inject_state'] = {'trang_thai': 'loi', 'loi': 'thư mục không tồn tại'}; loi.append('inject_state')
    else:
        try:
            ten = listdir(state_dir)
            pid = [x for x in ten if x.endswith('.pid')]
            han, han_loi = {}, []
            for x in ten:
                if x.endswith('.pause-deadline'):
                    try:
                        h = float(read(os.path.join(state_dir, x)))
                        if not math.isfinite(h): raise ValueError('không hữu hạn')
                        han[x] = h
                    except (OSError, ValueError):
                        han_loi.append(x)
            con_han = [k for k, h in han.items() if h > now.timestamp()]
            qua_han = [k for k, h in han.items() if h <= now.timestamp()]
            ghi = access(state_dir, os.W_OK)
            ng['inject_state'] = {'trang_thai': 'doc_duoc', 'pid': pid, 'han_con': con_han, 'han_qua_chua_go': qua_han,
                                  'han_khong_doc_duoc': han_loi, 'ghi_duoc': ghi, 'nguoi_goi_uid': os.getuid() if hasattr(os, 'getuid') else None}
            if pid or con_han or qua_han: con.append('inject_state')
            if han_loi: loi.append('inject_state_han_khong_hop_le')
            if not ghi: loi.append('inject_state_khong_ghi_duoc')
        except OSError as e:
            ng['inject_state'] = {'trang_thai': 'loi', 'loi': repr(e)[:200]}; loi.append('inject_state')
    kq = {'lenh': 'sach', 'utc': now.isoformat(), 'nguon': ng, 'con_can_thiep': con, 'chua_xac_minh': loi}
    if loi:
        kq['ket_luan'] = 'chua_xac_minh'; ma = 2
    elif con:
        kq['ket_luan'] = 'con_can_thiep'; ma = 1
    else:
        kq['ket_luan'] = 'sach'; ma = 0
    return in_ket(kq, ma)


# ---------------------------------------------------------------- dieu-phoi
def byte_dong_xong(p):
    with open(p, 'rb') as f:
        data = f.read()
    i = data.rfind(b'\n')
    return i + 1 if i >= 0 else 0


def doc_tien_trinh(pid, proc):
    """cmdline, RCA_ONLINE_OUT (chỉ biến này) và starttime (trường 22 của /proc/<pid>/stat)."""
    with open(f'{proc}/{pid}/cmdline', 'rb') as f:
        cmd = [x.decode('utf-8', 'replace') for x in f.read().split(b'\0') if x]
    with open(f'{proc}/{pid}/environ', 'rb') as f:
        env = [x.decode('utf-8', 'replace') for x in f.read().split(b'\0') if x.startswith(b'RCA_ONLINE_OUT=')]
    with open(f'{proc}/{pid}/stat', 'rb') as f:
        st = f.read().decode('utf-8', 'replace')
    start = st[st.rindex(')') + 2:].split()[19]  # sau "(comm)": trường 3 trở đi; starttime là trường 22
    return cmd, (env[0].split('=', 1)[1] if env else None), start


def dieu_phoi(out_dir, pid, g1, start_ref=None, proc='/proc', run=chay):
    """Tiến trình của đúng lượt và trạng thái OUT. Thiếu thư mục spool/su-co hoặc file offset → mã 2."""
    kq, chan, loi = {'lenh': 'dieu-phoi', 'out': out_dir, 'pid': pid}, [], []
    try:
        cmd, out_env, start = doc_tien_trinh(pid, proc)
        dung_lenh = any(x.endswith('orchestrator.py') for x in cmd) and 'chay' in cmd and g1 in cmd
        dung_out = out_env is not None and os.path.normpath(out_env) == os.path.normpath(out_dir)
        khop_start = start_ref is None or start == str(start_ref)
        kq['tien_trinh'] = {'song': True, 'dung_lenh': dung_lenh, 'rca_online_out': out_env, 'dung_out': dung_out,
                            'starttime': start, 'khop_starttime': khop_start, 'cua_luot': dung_lenh and dung_out and khop_start}
        if not kq['tien_trinh']['cua_luot']: chan.append('pid_khong_phai_bo_dieu_phoi_cua_luot')
    except FileNotFoundError:
        kq['tien_trinh'] = {'song': False, 'cua_luot': False}; chan.append('bo_dieu_phoi_da_chet')
    except (OSError, ValueError, IndexError) as e:
        kq['tien_trinh'] = {'loi': repr(e)[:200], 'cua_luot': False}; loi.append('tien_trinh')
    stop = [p for p in (os.path.join(out_dir, 'STOP'), STOP_CHUNG) if os.path.exists(p)]
    kq['stop'] = stop
    if stop: chan.append('co_STOP')
    ds = {}
    for con, tt, du in (('spool', 'canh-bao-', '.jsonl'), ('su-co', '', '.json')):
        try:
            ds[con] = liet_ke(os.path.join(out_dir, con), tt, du)
        except OSError as e:
            ds[con] = None; loi.append(ly_do_liet_ke(con, e))
    try:
        da_doc = doc_json(os.path.join(out_dir, 'spool-da-doc.json'))
        if not isinstance(da_doc, dict): raise ValueError('không phải object')
    except (OSError, ValueError) as e:
        da_doc = None; loi.append('spool-da-doc'); kq['spool_da_doc_loi'] = repr(e)[:200]
    tre, mat = [], []
    if da_doc is not None and ds['spool'] is not None:
        co_tren_dia = {os.path.basename(x) for x in ds['spool']}
        for ten, co in sorted(da_doc.items()):  # file đã có byte được đọc mà nay không còn: không kiểm được đã đọc hết
            if ten not in co_tren_dia and isinstance(co, int) and co > 0:
                mat.append({'file': ten, 'offset': co})
        if mat: loi.append(f'spool: {len(mat)} file đã đọc (có trong spool-da-doc.json) nay không còn')
        for p in ds['spool']:
            try:
                ten = os.path.basename(p); can = byte_dong_xong(p); co = da_doc.get(ten, 0)
            except OSError as e:
                loi.append('spool:' + os.path.basename(p)); continue
            if co != can: tre.append({'file': ten, 'offset': co, 'byte_dong_xong': can})
    kq['spool_chua_doc'] = tre; kq['spool_da_doc_mat'] = mat
    if tre: chan.append('spool_chua_doc_het')
    dang, trang = [], {}
    for p in ds['su-co'] or []:
        try:
            s = doc_json(p); trang[s['ma']] = s['trang_thai']
        except (OSError, ValueError, KeyError):
            loi.append('su-co:' + os.path.basename(p)); continue
        if s['trang_thai'] == 'dang_chay':
            b = s['buoc'][-1] if s.get('buoc') else {}
            dang.append({'ma': s['ma'], 'buoc': b.get('ten'), 'bat_dau_utc': b.get('bat_dau_utc')})
    kq['su_co'] = trang; kq['dang_chay'] = dang
    if dang: chan.append('co_ca_dang_chay')
    rc, out, err = run(['pgrep', '-af', 'stage_b|run_m1|chay_ca|g1_b|sau_v082|bo_sung'])
    kq['tien_trinh_con'] = [x for x in out.splitlines() if x and 'pgrep' not in x] if rc in (0, 1) else None
    if rc not in (0, 1): loi.append('pgrep')
    kq['chan'] = chan; kq['chua_xac_minh'] = loi
    kq['ket_luan'] = 'chua_xac_minh' if loi else ('chan' if chan else 'dat')
    return in_ket(kq, 2 if loi else (1 if chan else 0))


# ---------------------------------------------------------------- tim-test
def tim_test(out_dir, seq):
    tim, loi = [], []
    try:
        ds = liet_ke(os.path.join(out_dir, 'su-co'), '', '.json')
    except OSError as e:
        ds = []; loi.append(ly_do_liet_ke('su-co', e))
    for p in ds:
        try:
            s = doc_json(p)
        except (OSError, ValueError):
            loi.append('su-co:' + os.path.basename(p)); continue
        for i, a in enumerate(s.get('canh_bao', [])):
            if a.get('spool_seq') == seq:
                tim.append({'ma': s['ma'], 'lop': s['lop'], 'trang_thai': s['trang_thai'], 'ma_luat': a.get('ma_luat'),
                            'vi_tri': i, 'cach': 'mo_ca_moi' if i == 0 and s.get('canh_bao_dau', {}).get('spool_seq') == seq else 'ghep_vao_ca_co_san'})
    kq = {'lenh': 'tim-test', 'seq': seq, 'tim_thay': tim, 'chua_xac_minh': loi}
    if loi:
        kq['ket_luan'] = 'chua_xac_minh'; return in_ket(kq, 2)
    dat = len(tim) == 1 and tim[0]['ma_luat'] == 'TestAlert' and tim[0]['lop'] == 'quan-sat' and tim[0]['trang_thai'] == 'khong_chay_rca'
    kq['ket_luan'] = 'dat' if dat else ('chua_xac_minh' if not tim else 'khong_dat')
    return in_ket(kq, 0 if dat else (2 if not tim else 1))


# ---------------------------------------------------------------- g1
def ba_tap(g1, ban):
    cb = doc_json(os.path.join(g1, 'du-lieu', 'chi-muc-ban.json'))
    v = [x for x in cb['ban'] if x.get('ban') == ban]
    if len(v) != 1:
        raise ValueError(f'chi-muc-ban.json có {len(v)} phần tử ban={ban}')
    cm = doc_json(os.path.join(g1, 'du-lieu', ban, 'chi-muc.json'))
    dia = sorted(os.path.basename(p)[:-5] for p in liet_ke(os.path.join(g1, 'du-lieu', ban), '', '.json')
                 if os.path.basename(p) != 'chi-muc.json')  # lỗi liệt kê → OSError, nơi gọi trả mã 2
    return {'chi_muc_ban': sorted(v[0]['cac_ca']), 'chi_muc': sorted(x['ma'] for x in cm['su_co']), 'file_tren_dia': dia}


def g1_a2(g1, ban):
    try:
        t = ba_tap(g1, ban)
    except (OSError, ValueError, KeyError) as e:
        return in_ket({'lenh': 'g1-a2', 'ket_luan': 'chua_xac_minh', 'loi': repr(e)[:300]}, 2)
    return in_ket({'lenh': 'g1-a2', 'g1': g1, 'ban': ban, 'tap': t, 'ket_luan': 'dat'}, 0)


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def tep_cua_ca(g1, ban, ca):
    d = os.path.join(g1, 'du-lieu')
    ca_json = os.path.join(d, ban, ca + '.json')
    s = doc_json(ca_json)
    tep = [ca_json, os.path.join(d, ban, 'vue', ca + '.json'), os.path.join(d, ban, 'phat-lai', ca + '.json')]
    for svc in s.get('services', []):
        tep += [os.path.join(d, ban, 'thao-tac-vue', ca, svc + '.json'), os.path.join(d, 'trang-thai', ca, svc + '.json')]
    dg = os.path.join(g1, 'service-graph', ban)
    tep += [os.path.join(dg, ca + '.json'), os.path.join(dg, ca + '.status.json')]
    ke, thieu = [], []
    for p in tep:
        (ke.append({'duong': os.path.relpath(p, g1).replace(os.sep, '/'), 'sha256': sha(p)}) if os.path.isfile(p)
         else thieu.append(os.path.relpath(p, g1).replace(os.sep, '/')))
    st = os.path.join(dg, ca + '.status.json')
    do_thi, do_thi_loi = None, None
    if os.path.isfile(st):
        try:
            x = doc_json(st); do_thi = x.get('trang_thai')
            if do_thi is None: do_thi_loi = 'status.json thiếu trang_thai'
            elif do_thi != 'ok': do_thi_loi = {k: x.get(k) for k in ('trang_thai', 'loi', 'ly_do') if k in x}
        except (OSError, ValueError, AttributeError) as e:
            do_thi_loi = 'không đọc được status.json: ' + repr(e)[:120]
    return {'services': s.get('services', []), 'tep': ke, 'thieu': thieu, 'do_thi': do_thi, 'do_thi_loi': do_thi_loi,
            'do_thi_doc_duoc': do_thi is not None}


def g1_c1b(g1, ban, out_dir, a2):
    try:
        sau = ba_tap(g1, ban)
    except (OSError, ValueError, KeyError) as e:
        return in_ket({'lenh': 'g1-c1b', 'ket_luan': 'chua_xac_minh', 'loi': repr(e)[:300]}, 2)
    loi = []
    if a2.get('ket_luan') != 'dat' or a2.get('g1') != g1 or a2.get('ban') != ban or 'tap' not in a2:
        return in_ket({'lenh': 'g1-c1b', 'ket_luan': 'chua_xac_minh',
                       'loi': f"A2 không đạt hoặc khác bộ/bản: g1={a2.get('g1')} ban={a2.get('ban')}"}, 2)
    truoc = a2['tap']
    try:
        ds = liet_ke(os.path.join(out_dir, 'su-co'), '', '.json')
    except OSError as e:
        ds = []; loi.append(ly_do_liet_ke('su-co', e))
    g1_ok = set()
    for p in ds:
        try:
            s = doc_json(p)
        except (OSError, ValueError):
            loi.append('su-co:' + os.path.basename(p)); continue
        if s.get('ma_ca_m1') and any(b.get('ten') == 'g1' and b.get('ok') for b in s.get('buoc', [])):
            g1_ok.add(s['ma_ca_m1'])
    moi = {k: sorted(set(sau[k]) - set(truoc[k])) for k in sau}
    mat = {k: sorted(set(truoc[k]) - set(sau[k])) for k in sau}
    tap = {'g1_hoan_tat': sorted(g1_ok), **{'moi_' + k: v for k, v in moi.items()}}
    lech = sorted(set().union(*map(set, tap.values())) - set.intersection(*map(set, tap.values())))
    ca = {}
    for m in sorted(set(moi['file_tren_dia']) | g1_ok):
        try:
            ca[m] = tep_cua_ca(g1, ban, m)
        except (OSError, ValueError) as e:
            ca[m] = {'loi': repr(e)[:200]}
    kq = {'lenh': 'g1-c1b', 'tap': tap, 'lech': lech, 'ma_cu_bien_mat': mat, 'ca': ca}
    for m, c in ca.items():
        if c.get('loi') or (isinstance(c.get('do_thi_loi'), str) and not c.get('do_thi_doc_duoc')):
            loi.append(f'ca {m}: ' + str(c.get('loi') or c.get('do_thi_loi'))[:160])
    kq['chua_xac_minh'] = loi
    xau = lech or any(mat.values()) or any(c.get('thieu') or (c.get('do_thi_doc_duoc') and c.get('do_thi_loi')) for c in ca.values())
    if loi:
        kq['ket_luan'] = 'chua_xac_minh'; return in_ket(kq, 2)
    kq['ket_luan'] = 'khong_dat' if xau else 'dat'
    return in_ket(kq, 1 if xau else 0)


# ---------------------------------------------------------------- bo-nhan
def tin_trong(dong, tu, den):
    """Trả (tập khóa, danh sách dòng không xác định). Khóa = (fingerprint, startsAt, status) của alert có startsAt trong [tu, den);
    UID luật giữ riêng để đọc. Dòng/alert không giải mã được ghi kèm giờ nhận."""
    khoa, uid, khong_ro = set(), {}, []
    nhan = dong.get('nhan_webhook_utc')
    b = dong.get('than')
    if isinstance(b, str):
        try: b = json.loads(b)
        except ValueError: b = None
    if not isinstance(b, dict):
        return khoa, uid, [{'nhan_webhook_utc': nhan, 'ly_do': 'thân tin không giải mã được'}]
    ds = b.get('alerts')
    if not isinstance(ds, list):  # REVIEW-18 R3: thiếu/sai mảng alerts không phải là im lặng
        return khoa, uid, [{'nhan_webhook_utc': nhan, 'ly_do': 'thân tin thiếu mảng alerts'}]
    for a in ds:
        if not isinstance(a, dict):
            khong_ro.append({'nhan_webhook_utc': nhan, 'ly_do': 'alert không phải object'}); continue
        try: s = epoch(a['startsAt'])
        except (KeyError, ValueError, AttributeError, TypeError):
            khong_ro.append({'nhan_webhook_utc': nhan, 'ly_do': 'alert thiếu/sai startsAt'}); continue
        if tu <= s < den:
            k = (a.get('fingerprint'), a['startsAt'], a.get('status'))
            if k[0] is None:
                khong_ro.append({'nhan_webhook_utc': nhan, 'ly_do': 'alert thiếu fingerprint'}); continue
            if k[2] not in ('firing', 'resolved'):  # bộ gom chỉ nhận hai trạng thái này (incidents.py:94–100)
                khong_ro.append({'nhan_webhook_utc': nhan, 'ly_do': 'alert thiếu/sai status'}); continue
            lb = a.get('labels')
            lb = lb if isinstance(lb, dict) else {}
            khoa.add(k); uid[k] = lb.get('t072_uid') or lb.get('alertname')
    return khoa, uid, khong_ro


def bo_nhan(out_dir, tu, den, nhe=BO_NHAN_NHE):
    """So hai bộ nhận theo (fingerprint, startsAt, status). Dòng không xác định có giờ nhận ≥ đầu cửa sổ (hoặc không có giờ)
    có thể mang startsAt trong cửa sổ → mã 2; nhận trước đầu cửa sổ thì không thể (startsAt ≤ giờ nhận), chỉ ghi lại."""
    kq, loi = {'lenh': 'bo-nhan', 'cua_so': [tu, den]}, []
    try:
        ds_spool = liet_ke(os.path.join(out_dir, 'spool'), 'canh-bao-', '.jsonl')
    except OSError as e:
        ds_spool = []; loi.append(ly_do_liet_ke('spool', e))
    tap, uid, kr = {}, {}, {}
    for nguon, ds in (('bo_nhan_nhe', [nhe]), ('spool', ds_spool)):
        s, krn = set(), []
        for p in ds:
            try:
                for l in doc_text(p).splitlines():
                    if not l.strip(): continue
                    try: dong = json.loads(l)
                    except ValueError:
                        krn.append({'nhan_webhook_utc': None, 'ly_do': 'dòng không phải JSON'}); continue
                    if not isinstance(dong, dict):
                        krn.append({'nhan_webhook_utc': None, 'ly_do': 'dòng không phải object'}); continue
                    k, u, x = tin_trong(dong, tu, den); s |= k; uid.update(u); krn += x
            except OSError as e:
                loi.append(f'{nguon}:{repr(e)[:120]}')
        tap[nguon] = s; kr[nguon] = krn
    def lien_quan(x):
        try: return x['nhan_webhook_utc'] is None or epoch(x['nhan_webhook_utc']) >= tu
        except (ValueError, AttributeError, TypeError): return True
    for nguon, krn in kr.items():
        lq = [x for x in krn if lien_quan(x)]
        kq['khong_xac_dinh_' + nguon] = lq
        kq['bo_qua_truoc_cua_so_' + nguon] = len(krn) - len(lq)  # nhận trước đầu cửa sổ: chỉ đếm, không chặn
        if lq: loi.append(f'{nguon}: {len(lq)} dòng/alert không xác định có thể thuộc cửa sổ')
    f = lambda ks: [[uid.get(k), *k] for k in sorted(ks)]  # sắp theo khóa so; UID chỉ để đọc, có thể null (REVIEW-19 R1)
    kq['chi_bo_nhan_nhe'] = f(tap['bo_nhan_nhe'] - tap['spool'])
    kq['chi_spool'] = f(tap['spool'] - tap['bo_nhan_nhe'])
    kq['ca_hai'] = f(tap['spool'] & tap['bo_nhan_nhe'])
    kq['chua_xac_minh'] = loi
    kq['ket_luan'] = 'chua_xac_minh' if loi else ('lech' if kq['chi_bo_nhan_nhe'] or kq['chi_spool'] else 'khop')
    return in_ket(kq, 2 if loi else (1 if kq['ket_luan'] == 'lech' else 0))


def main(a):
    if not a: raise SystemExit(__doc__)
    c = a[0]
    if c == 'chup': return chup()
    if c == 'so-chup': return so_chup(doc_json(a[1]), doc_json(a[2]), [x for x in (a[3] if len(a) > 3 else '').split(',') if x])
    if c == 'sach': return sach()
    if c == 'dieu-phoi': return dieu_phoi(a[1], int(a[2]), a[3], a[4] if len(a) > 4 else None)
    if c == 'tim-test': return tim_test(a[1], int(a[2]))
    if c == 'g1-a2': return g1_a2(a[1], a[2])
    if c == 'g1-c1b': return g1_c1b(a[1], a[2], a[3], json.loads(base64.b64decode(a[4])))
    if c == 'bo-nhan': return bo_nhan(a[1], float(a[2]), float(a[3]))
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

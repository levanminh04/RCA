"""Kiểm thử cục bộ cho kiem_demo.py (chạy trên laptop: `py -3 -B -m unittest results/T-076/exp-app/kiem/test_kiem_demo.py -v`
từ gốc repo). Dùng hai file sự cố E5 đã lưu (`results/T-073/e5/su-co/`, khớp `results/T-073/e5/SHA256SUMS`) và các ca giả."""
import base64, contextlib, datetime as dt, io, json, os, pathlib, shutil, sys, tempfile, unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
import kiem_demo as K  # noqa: E402

E5 = ROOT / 'results' / 'T-073' / 'e5' / 'su-co'
NOW = dt.datetime(2026, 12, 1, 3, 0, tzinfo=dt.timezone.utc)


def goi(fn, *a, **k):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ma = fn(*a, **k)
    return ma, json.loads(buf.getvalue())


def chan_scandir(*duoi):
    """Giả lỗi quyền khi liệt kê thư mục có đường dẫn kết thúc bằng một trong `duoi` (không đuôi nào = mọi thư mục).
    Thư mục vẫn tồn tại; chỉ thao tác liệt kê hỏng (REVIEW-18 R1)."""
    that = os.scandir
    def f(path='.'):
        if not duoi or str(path).replace(os.sep, '/').rstrip('/').endswith(duoi):
            raise PermissionError(13, 'EACCES', str(path))
        return that(path)
    return mock.patch.object(K.os, 'scandir', side_effect=f)


class Runner:
    """Giả lập lệnh: khóa là tuple tiền tố của lệnh → (rc, stdout)."""
    def __init__(self, bang):
        self.bang = bang

    def __call__(self, cmd):
        for k, v in self.bang.items():
            if tuple(cmd[:len(k)]) == k:
                return v[0], v[1], ''
        return 127, '', 'không có lệnh giả'


def bang_sach(doi=None):
    b = {
        ('docker', 'inspect', K.PAY): (0, 'false\n'),
        ('docker', 'exec', K.BOOK): (0, 'COMMAND\njava -jar app.jar\n'),
        ('sudo', '-n', 'ls', '-A', K.FAULTS + '/booking-service/control'): (0, ''),
        ('sudo', '-n', 'ls', '-A', K.FAULTS + '/event-service/control'): (0, ''),
        ('curl',): (0, json.dumps({'event-db': {'toxics': []}})),
    }
    b.update(doi or {})
    return b


class Sach(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def chay(self, bang, **k):
        return goi(K.sach, run=Runner(bang), now=NOW, state_dir=self.d, **k)

    def test_sach(self):
        ma, kq = self.chay(bang_sach())
        self.assertEqual((ma, kq['ket_luan']), (0, 'sach'))
        self.assertEqual(kq['nguon']['lease_booking-service']['trang_thai'], 'vang')

    def test_pause_rong_la_chua_xac_minh(self):  # REVIEW-15 R1: stdout rỗng không được coi là sạch
        ma, kq = self.chay(bang_sach({('docker', 'inspect', K.PAY): (1, '')}))
        self.assertEqual((ma, kq['ket_luan']), (2, 'chua_xac_minh'))

    def test_dot_rong_la_chua_xac_minh(self):
        ma, kq = self.chay(bang_sach({('docker', 'exec', K.BOOK): (0, '')}))
        self.assertEqual(ma, 2)

    def test_ls_loi_khac_file_vang(self):  # REVIEW-16 R2: không đọc được thư mục ≠ không có lease
        ma, kq = self.chay(bang_sach({('sudo', '-n', 'ls', '-A', K.FAULTS + '/event-service/control'): (1, '')}))
        self.assertEqual((ma, kq['nguon']['lease_event-service']['trang_thai']), (2, 'loi'))

    def test_lease_json_hong(self):
        b = bang_sach({('sudo', '-n', 'ls', '-A', K.FAULTS + '/booking-service/control'): (0, 'control.json\n'),
                         ('sudo', '-n', 'cat'): (0, '{hỏng')})
        ma, kq = self.chay(b)
        self.assertEqual((ma, kq['nguon']['lease_booking-service']['buoc']), (2, 'json'))

    def test_lease_con_han_va_off(self):
        con = json.dumps({'action': 'pool.hold', 'expiresAt': (NOW + dt.timedelta(minutes=1)).isoformat()})
        b = bang_sach({('sudo', '-n', 'ls', '-A', K.FAULTS + '/booking-service/control'): (0, 'control.json\n'),
                         ('sudo', '-n', 'cat'): (0, con)})
        self.assertEqual(self.chay(b)[0], 1)
        off = json.dumps({'action': 'off', 'expiresAt': (NOW + dt.timedelta(minutes=1)).isoformat()})
        b[('sudo', '-n', 'cat')] = (0, off)
        self.assertEqual(self.chay(b)[0], 0)

    def test_toxic_va_curl_loi(self):
        b = bang_sach({('curl',): (0, json.dumps({'event-db': {'toxics': [{'name': 't063'}]}}))})
        self.assertEqual(self.chay(b)[1]['ket_luan'], 'con_can_thiep')
        b[('curl',)] = (22, '')
        self.assertEqual(self.chay(b)[1]['ket_luan'], 'chua_xac_minh')

    def test_han_khong_hop_le(self):  # REVIEW-17 R6: nan và lỗi đọc → chưa xác minh, không phải sạch / còn can thiệp
        f = os.path.join(self.d, 'PAUSE-PAYMENT.pause-deadline')
        open(f, 'w').close()
        with open(f, 'w') as g: g.write('nan')
        self.assertEqual(self.chay(bang_sach())[1]['ket_luan'], 'chua_xac_minh')

        def doc_loi(p): raise PermissionError(p)
        ma, kq = goi(K.sach, run=Runner(bang_sach()), now=NOW, state_dir=self.d, read=doc_loi)
        self.assertEqual((ma, kq['nguon']['inject_state']['han_khong_doc_duoc']), (2, ['PAUSE-PAYMENT.pause-deadline']))

    def test_inject_state(self):
        with open(os.path.join(self.d, 'PAUSE-PAYMENT.pause-deadline'), 'w') as g: g.write(str(NOW.timestamp() - 5))
        ma, kq = self.chay(bang_sach())
        self.assertEqual((ma, kq['nguon']['inject_state']['han_qua_chua_go']), (1, ['PAUSE-PAYMENT.pause-deadline']))
        ma, kq = goi(K.sach, run=Runner(bang_sach()), now=NOW, state_dir=os.path.join(self.d, 'khong-co'))
        self.assertEqual(ma, 2)


class DieuPhoi(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp())
        (self.d / 'out' / 'spool').mkdir(parents=True); (self.d / 'out' / 'su-co').mkdir()
        (self.d / 'proc' / '42').mkdir(parents=True)
        self.tien_trinh(42, str(self.d / 'out'), 777)
        sp = self.d / 'out' / 'spool' / 'canh-bao-20261201.jsonl'
        sp.write_bytes(b'{"seq": 1}\n{"seq": 2}\n{"seq": 3')  # dòng cuối chưa xong
        (self.d / 'out' / 'spool-da-doc.json').write_text(json.dumps({sp.name: 22}))
        self.run_ = Runner({('pgrep',): (1, '')})

    def tien_trinh(self, pid, out, start, g1='/G1'):
        d = self.d / 'proc' / str(pid); d.mkdir(parents=True, exist_ok=True)
        (d / 'cmdline').write_bytes(b'python3\0-B\0/opt/flashticket-rca/rca/online/orchestrator.py\0chay\0--ra\0' + g1.encode() + b'\0')
        (d / 'environ').write_bytes(b'HOME=/home/ubuntu\0RCA_ONLINE_OUT=' + out.encode() + b'\0SECRET=khong-doc\0')
        tr = ['S'] + ['0'] * 18 + [str(start)] + ['0'] * 10  # trường 3..: starttime ở vị trí 22
        (d / 'stat').write_bytes(f'{pid} (python3 x) '.encode() + ' '.join(tr).encode())

    def tearDown(self):
        shutil.rmtree(self.d)

    def chay(self, pid=42, out=None, start=None):
        return goi(K.dieu_phoi, out or str(self.d / 'out'), pid, '/G1', start, proc=str(self.d / 'proc'), run=self.run_)

    def test_dat(self):  # offset tới dòng hoàn chỉnh cuối là đủ
        self.assertEqual(self.chay()[0], 0)

    def test_chet_va_dang_chay(self):  # REVIEW-16 R5
        s = {'ma': 'bx', 'trang_thai': 'dang_chay', 'buoc': [{'ten': 'v082', 'bat_dau_utc': 'x'}]}
        (self.d / 'out' / 'su-co' / 'bx.json').write_text(json.dumps(s))
        ma, kq = self.chay(pid=43)
        self.assertEqual(ma, 1)
        self.assertIn('bo_dieu_phoi_da_chet', kq['chan']); self.assertIn('co_ca_dang_chay', kq['chan'])

    def test_offset_tre(self):
        (self.d / 'out' / 'spool-da-doc.json').write_text(json.dumps({'canh-bao-20261201.jsonl': 11}))
        self.assertIn('spool_chua_doc_het', self.chay()[1]['chan'])

    def test_starttime(self):  # REVIEW-17 R3: PID đổi chủ (starttime khác A7) không còn là của lượt
        self.assertEqual(self.chay(start='777')[0], 0)
        ma, kq = self.chay(start='778')
        self.assertEqual((ma, kq['tien_trinh']['cua_luot']), (1, False))
        self.assertNotIn('SECRET', json.dumps(kq))  # chỉ đọc RCA_ONLINE_OUT

    def test_out_sai_va_khong_doc_duoc(self):  # REVIEW-17 R3: OUT không tồn tại, thiếu offset → mã 2, không phải đạt
        ma, kq = self.chay(out=str(self.d / 'khong-co'))
        self.assertEqual(ma, 2)
        self.assertFalse(kq['tien_trinh']['dung_out'])
        (self.d / 'out' / 'spool-da-doc.json').unlink()
        self.assertEqual(self.chay()[0], 2)

    def test_g1_chung_khac_out(self):  # cùng G1, tiến trình của lượt khác (OUT khác)
        self.tien_trinh(44, str(self.d / 'out-khac'), 777)
        ma, kq = self.chay(pid=44)
        self.assertEqual((ma, kq['tien_trinh']['dung_lenh'], kq['tien_trinh']['dung_out']), (1, True, False))

    def test_liet_ke_loi(self):  # REVIEW-18 R1: thư mục còn nhưng không liệt kê được → mã 2, không phải đã đọc hết
        for con in ('spool', 'su-co'):
            with chan_scandir(con):
                ma, kq = self.chay()
            self.assertEqual(ma, 2, con)
            self.assertTrue(any(x.startswith(con + ': không liệt kê được') for x in kq['chua_xac_minh']), kq['chua_xac_minh'])

    def test_file_spool_da_doc_mat(self):  # REVIEW-18 R1: tên trong sổ offset (đã đọc byte) mà file mất → mã 2
        (self.d / 'out' / 'spool' / 'canh-bao-20261201.jsonl').unlink()
        ma, kq = self.chay()
        self.assertEqual((ma, kq['spool_da_doc_mat']), (2, [{'file': 'canh-bao-20261201.jsonl', 'offset': 22}]))
        (self.d / 'out' / 'spool-da-doc.json').write_text('{}')  # thư mục rỗng thật, chưa đọc gì: hợp lệ
        self.assertEqual(self.chay()[0], 0)

    def test_c1_con_ghi(self):  # REVIEW-18 R2: STOP + file sự cố hỏng + g1_b còn chạy → mã 2 (không phải mã 1 "chỉ STOP")
        (self.d / 'out' / 'STOP').write_text('')
        (self.d / 'out' / 'su-co' / 'bad.json').write_text('{hỏng', encoding='utf-8')
        self.run_ = Runner({('pgrep',): (0, '71 python3 g1_b.py --id x\n')})
        ma, kq = self.chay(start='777')
        self.assertEqual((ma, kq['tien_trinh']['cua_luot'], kq['dang_chay']), (2, True, []))
        self.assertEqual(kq['tien_trinh_con'], ['71 python3 g1_b.py --id x'])
        self.assertIn('su-co:bad.json', kq['chua_xac_minh'])
        (self.d / 'out' / 'su-co' / 'bad.json').unlink()
        self.run_ = Runner({('pgrep',): (1, '')})
        ma, kq = self.chay(start='777')  # điều kiện được TERM ở C1: mã 1, chỉ co_STOP, không tiến trình con
        self.assertEqual((ma, kq['chan'], kq['chua_xac_minh'], kq['tien_trinh_con']), (1, ['co_STOP'], [], []))


class TimTest(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp()); (self.d / 'su-co').mkdir()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_e5_mo_ca_moi(self):  # ca E5 đã lưu: Test ở spool_seq 1 mở ca quan-sat bfa21268f6
        shutil.copy(E5 / 'bfa21268f6.json', self.d / 'su-co')
        shutil.copy(E5 / 'bbc0a6d44f.json', self.d / 'su-co')
        ma, kq = goi(K.tim_test, str(self.d), 1)
        self.assertEqual((ma, kq['tim_thay'][0]['ma'], kq['tim_thay'][0]['cach']), (0, 'bfa21268f6', 'mo_ca_moi'))

    def test_ghep_vao_ca_co_san(self):  # REVIEW-16 R3: Test ghép sau DatasourceNoData vẫn đạt
        s = K.doc_json(E5 / 'bfa21268f6.json')
        test = dict(s['canh_bao'][0], spool_seq=2)
        noda = dict(s['canh_bao'][0], spool_seq=1, ma_luat='DatasourceNoData')
        s['canh_bao'] = [noda, test]; s['canh_bao_dau'] = dict(s['canh_bao_dau'], spool_seq=1, ma_luat='DatasourceNoData')
        (self.d / 'su-co' / 'x.json').write_text(json.dumps(s))
        ma, kq = goi(K.tim_test, str(self.d), 2)
        self.assertEqual((ma, kq['tim_thay'][0]['cach']), (0, 'ghep_vao_ca_co_san'))

    def test_khong_thay(self):
        self.assertEqual(goi(K.tim_test, str(self.d), 9)[0], 2)

    def test_su_co_hong(self):
        (self.d / 'su-co' / 'h.json').write_text('{hỏng', encoding='utf-8')
        self.assertEqual(goi(K.tim_test, str(self.d), 1)[1]['ket_luan'], 'chua_xac_minh')

    def test_liet_ke_loi(self):  # REVIEW-18 R1
        shutil.copy(E5 / 'bfa21268f6.json', self.d / 'su-co')
        with chan_scandir('su-co'):
            self.assertEqual(goi(K.tim_test, str(self.d), 1)[0], 2)


def tao_ca(g1, ban, ca, services=('payment-service',), do_thi=True, thieu=()):
    d = g1 / 'du-lieu'
    tep = {d / ban / f'{ca}.json': {'services': list(services)}, d / ban / 'vue' / f'{ca}.json': {}, d / ban / 'phat-lai' / f'{ca}.json': {}}
    for s in services:
        tep[d / ban / 'thao-tac-vue' / ca / f'{s}.json'] = {}; tep[d / 'trang-thai' / ca / f'{s}.json'] = {}
    if do_thi:
        tep[g1 / 'service-graph' / ban / f'{ca}.json'] = {}; tep[g1 / 'service-graph' / ban / f'{ca}.status.json'] = {'trang_thai': 'ok'}
    for p, v in tep.items():
        if p.name in thieu: continue
        p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(v))


def chi_muc(g1, ban, ma):
    (g1 / 'du-lieu').mkdir(parents=True, exist_ok=True)
    (g1 / 'du-lieu' / 'chi-muc-ban.json').write_text(json.dumps({'ban': [{'ban': 'khac', 'cac_ca': ['z']}, {'ban': ban, 'cac_ca': list(ma)}]}))
    (g1 / 'du-lieu' / ban).mkdir(parents=True, exist_ok=True)
    (g1 / 'du-lieu' / ban / 'chi-muc.json').write_text(json.dumps({'su_co': [{'ma': m} for m in ma]}))


class G1(unittest.TestCase):
    BAN = 'V082'

    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp()); self.g1 = self.d / 'g1'; self.out = self.d / 'out'
        (self.out / 'su-co').mkdir(parents=True)
        tao_ca(self.g1, self.BAN, 'X'); chi_muc(self.g1, self.BAN, ['X'])
        self.a2 = goi(K.g1_a2, str(self.g1), self.BAN)[1]

    def tearDown(self):
        shutil.rmtree(self.d)

    def su_co(self, ma, ca, g1_ok=True):
        (self.out / 'su-co' / f'{ma}.json').write_text(json.dumps({'ma': ma, 'ma_ca_m1': ca, 'buoc': [{'ten': 'g1', 'ok': g1_ok}]}))

    def c1b(self):
        return goi(K.g1_c1b, str(self.g1), self.BAN, str(self.out), self.a2)

    def test_a2_ba_tap(self):
        self.assertEqual(self.a2['tap'], {'chi_muc_ban': ['X'], 'chi_muc': ['X'], 'file_tren_dia': ['X']})

    def test_khong_sinh_ca_la_dat(self):  # REVIEW-15 R2 / REVIEW-16: ca cũ X không làm lệch
        self.assertEqual(self.c1b()[0], 0)

    def test_ca_moi_day_du(self):
        tao_ca(self.g1, self.BAN, 'Y', services=('payment-service', 'booking-service')); chi_muc(self.g1, self.BAN, ['X', 'Y']); self.su_co('b1', 'Y')
        ma, kq = self.c1b()
        self.assertEqual((ma, kq['lech']), (0, []))
        self.assertEqual(len(kq['ca']['Y']['tep']), 9)  # 3 + 2×2 + 2 đồ thị

    def test_xuat_do_thieu_chi_muc(self):  # file ca có, chỉ mục chưa nối
        tao_ca(self.g1, self.BAN, 'Y'); self.su_co('b1', 'Y', g1_ok=False)
        ma, kq = self.c1b()
        self.assertEqual((ma, kq['lech']), (1, ['Y']))

    def test_a2_khac_bo_ban_va_thieu_su_co(self):  # REVIEW-17 R5
        a2 = dict(self.a2, ban='khac')
        self.assertEqual(goi(K.g1_c1b, str(self.g1), self.BAN, str(self.out), a2)[0], 2)
        a2 = dict(self.a2, g1='/bo-khac')
        self.assertEqual(goi(K.g1_c1b, str(self.g1), self.BAN, str(self.out), a2)[0], 2)
        self.assertEqual(goi(K.g1_c1b, str(self.g1), self.BAN, str(self.d / 'khong-co'), self.a2)[0], 2)

    def test_status_do_thi_hong_va_loi(self):  # REVIEW-17 R5
        tao_ca(self.g1, self.BAN, 'Y'); chi_muc(self.g1, self.BAN, ['X', 'Y']); self.su_co('b1', 'Y')
        st = self.g1 / 'service-graph' / self.BAN / 'Y.status.json'
        st.write_text('{hỏng', encoding='utf-8')
        self.assertEqual(self.c1b()[0], 2)
        st.write_text(json.dumps({'trang_thai': 'loi_dung_do_thi', 'loi': 'thiếu trace'}))
        ma, kq = self.c1b()
        self.assertEqual((ma, kq['ca']['Y']['do_thi_loi']['trang_thai']), (1, 'loi_dung_do_thi'))

    def test_liet_ke_loi(self):  # REVIEW-18 R1 và N1: lỗi liệt kê su-co/ hoặc thư mục bản G1 → mã 2, không phải "không có ca mới"
        with chan_scandir('su-co'):
            self.assertEqual(self.c1b()[0], 2)
        with chan_scandir('du-lieu/' + self.BAN):
            self.assertEqual(goi(K.g1_a2, str(self.g1), self.BAN)[0], 2)
            self.assertEqual(self.c1b()[0], 2)

    def test_thieu_file_service_va_ma_cu_mat(self):
        tao_ca(self.g1, self.BAN, 'Y', thieu=('payment-service.json',)); chi_muc(self.g1, self.BAN, ['Y']); self.su_co('b1', 'Y')
        ma, kq = self.c1b()
        self.assertEqual(ma, 1)
        self.assertEqual(kq['ma_cu_bien_mat']['chi_muc'], ['X'])
        self.assertTrue(kq['ca']['Y']['thieu'])


class SoChup(unittest.TestCase):
    def c(self, **k):
        return dict({'id': '1', 'started_at': 's1', 'restart_count': 0, 'status': 'running'}, **k)

    def test_restart_bang_so_nhung_doi_started(self):  # REVIEW-16 R4: cùng RestartCount vẫn phải thấy StartedAt mới
        a = {'utc': 'a', 'ket_luan': 'dat', 'container': {'g': self.c()}}
        b = {'utc': 'b', 'ket_luan': 'dat', 'container': {'g': self.c(started_at='s2'), 'n': self.c(id='2')}}
        ma, kq = goi(K.so_chup, a, b, ['g'])
        self.assertEqual(ma, 1)
        self.assertEqual(sorted(x['loai'] for x in kq['doi']), ['doi_started_at', 'moi'])

    def test_collector_exited(self):  # REVIEW-17 R2: dừng mà ID/StartedAt/RestartCount giữ nguyên
        a = {'utc': 'a', 'ket_luan': 'dat', 'container': {'col': self.c()}}
        b = {'utc': 'b', 'ket_luan': 'dat', 'container': {'col': self.c(status='exited')}}
        ma, kq = goi(K.so_chup, a, b, ['col'])
        self.assertEqual(ma, 1)
        self.assertIn('doi_status', [x['loai'] for x in kq['doi']])

    def test_ban_chup_loi_hoac_thieu_thanh_phan(self):  # REVIEW-17 R2
        tot = {'utc': 'a', 'ket_luan': 'dat', 'container': {'col': self.c()}}
        hong = {'utc': 'b', 'ket_luan': 'chua_xac_minh', 'container': {}, 'loi': [{'ten': 'col', 'rc': 1}]}
        self.assertEqual(goi(K.so_chup, hong, hong)[0], 2)
        self.assertEqual(goi(K.so_chup, tot, tot, ['col', 'prom'])[0], 2)


class BoNhan(unittest.TestCase):
    def test_lech_va_khop(self):
        d = pathlib.Path(tempfile.mkdtemp())
        try:
            (d / 'spool').mkdir()
            al = {'alerts': [{'labels': {'t072_uid': 't072-p95-payment'}, 'fingerprint': 'f1', 'startsAt': '2026-12-01T03:00:00Z', 'status': 'firing'}]}
            nhe = d / 'webhook.jsonl'
            nhe.write_text(json.dumps({'than': json.dumps(al)}) + '\n')  # bộ nhận nhẹ: thân là chuỗi
            sp = d / 'spool' / 'canh-bao-20261201.jsonl'
            sp.write_text('')
            t = dt.datetime(2026, 12, 1, 3, tzinfo=dt.timezone.utc).timestamp()
            ma, kq = goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))
            self.assertEqual((ma, len(kq['chi_bo_nhan_nhe'])), (1, 1))
            sp.write_text(json.dumps({'seq': 1, 'than': al}) + '\n')  # spool: thân đã parse
            self.assertEqual(goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))[0], 0)
            self.assertEqual(goi(K.bo_nhan, str(d), t + 1, t + 10, nhe=str(nhe))[1]['ca_hai'], [])
            self.assertEqual(goi(K.bo_nhan, str(d / 'khong-co'), t - 10, t + 10, nhe=str(nhe))[0], 2)  # thiếu spool ≠ lệch
            # REVIEW-17 R4: hai đầu dò cùng luật/giờ/trạng thái, khác fingerprint; spool thiếu một
            a2 = {'labels': {'t072_uid': 't072-live'}, 'fingerprint': 'fa', 'startsAt': '2026-12-01T03:00:00Z', 'status': 'firing'}
            b2 = dict(a2, fingerprint='fb')
            nhe.write_text(json.dumps({'than': json.dumps({'alerts': [a2, b2]})}) + '\n')
            sp.write_text(json.dumps({'seq': 1, 'than': {'alerts': [b2]}}) + '\n')
            ma, kq = goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))
            self.assertEqual((ma, kq['chi_bo_nhan_nhe']), (1, [['t072-live', 'fa', '2026-12-01T03:00:00Z', 'firing']]))
            # thân hỏng (bộ nhận nhẹ lưu chuỗi) và than=null (spool) nhận sau đầu cửa sổ → chưa xác minh
            nhe.write_text(json.dumps({'nhan_webhook_utc': '2026-12-01T03:00:05Z', 'than': '{hỏng'}) + '\n')
            sp.write_text(json.dumps({'seq': 1, 'nhan_webhook_utc': '2026-12-01T03:00:05Z', 'than': None, 'than_tho': 'x'}) + '\n')
            self.assertEqual(goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))[1]['ket_luan'], 'chua_xac_minh')
            # nhận trước đầu cửa sổ: không thể mang startsAt trong cửa sổ → chỉ ghi, không chặn
            nhe.write_text(json.dumps({'nhan_webhook_utc': '2026-12-01T02:00:00Z', 'than': '{hỏng'}) + '\n')
            sp.write_text('')
            ma, kq = goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))
            self.assertEqual((ma, kq['bo_qua_truoc_cua_so_bo_nhan_nhe']), (0, 1))
        finally:
            shutil.rmtree(d)

    def test_liet_ke_va_than_sai_cau_truc(self):  # REVIEW-18 R1, R3
        d = pathlib.Path(tempfile.mkdtemp())
        try:
            (d / 'spool').mkdir()
            nhe = d / 'webhook.jsonl'; sp = d / 'spool' / 'canh-bao-20261201.jsonl'
            nhe.write_text(''); sp.write_text('')
            t = dt.datetime(2026, 12, 1, 3, tzinfo=dt.timezone.utc).timestamp()
            bn = lambda: goi(K.bo_nhan, str(d), t - 10, t + 10, nhe=str(nhe))
            self.assertEqual(bn()[0], 0)  # hai nguồn đọc được, thật sự không có tin: hợp lệ
            with chan_scandir('spool'):
                self.assertEqual(bn()[0], 2)
            nhan = '2026-12-01T03:00:05Z'
            for than in ({}, {'alerts': None}, {'alerts': [1]},
                         {'alerts': [{'fingerprint': 'f', 'startsAt': '2026-12-01T03:00:00Z'}]},
                         {'alerts': [{'fingerprint': 'f', 'startsAt': '2026-12-01T03:00:00Z', 'status': 'x'}]}):
                dong = json.dumps({'nhan_webhook_utc': nhan, 'than': than}) + '\n'
                nhe.write_text(dong); sp.write_text(dong)
                ma, kq = bn()
                self.assertEqual((ma, kq['ca_hai']), (2, []), than)
            nhe.write_text('[1, 2]\n'); sp.write_text('')  # dòng JSON không phải object
            self.assertEqual(bn()[0], 2)
            ok = {'alerts': [{'fingerprint': 'f', 'startsAt': '2026-12-01T03:00:00Z', 'status': 'resolved', 'labels': 'x'}]}
            dong = json.dumps({'nhan_webhook_utc': nhan, 'than': ok}) + '\n'
            nhe.write_text(dong); sp.write_text(dong)
            self.assertEqual(bn()[1]['ca_hai'], [[None, 'f', '2026-12-01T03:00:00Z', 'resolved']])
        finally:
            shutil.rmtree(d)

    def test_uid_tron_null_va_chu(self):  # REVIEW-19 R1: một alert không UID, một alert có UID trong cùng cửa sổ
        d = pathlib.Path(tempfile.mkdtemp())
        try:
            (d / 'spool').mkdir()
            nhe = d / 'webhook.jsonl'; sp = d / 'spool' / 'canh-bao-1.jsonl'
            a = {'fingerprint': 'aa', 'startsAt': '1970-01-01T00:00:15Z', 'status': 'resolved', 'labels': {}}
            b = {'fingerprint': 'bb', 'startsAt': '1970-01-01T00:00:15Z', 'status': 'resolved', 'labels': {'t072_uid': 't072-live'}}
            def ghi(nhe_al, sp_al):
                nhe.write_text(json.dumps({'nhan_webhook_utc': '1970-01-01T00:00:16Z', 'than': json.dumps({'alerts': nhe_al})}) + '\n')
                sp.write_text(json.dumps({'nhan_webhook_utc': '1970-01-01T00:00:16Z', 'than': {'alerts': sp_al}}) + '\n')
            hai = [[None, 'aa', '1970-01-01T00:00:15Z', 'resolved'], ['t072-live', 'bb', '1970-01-01T00:00:15Z', 'resolved']]
            ghi([a, b], [a, b])
            ma, kq = goi(K.bo_nhan, str(d), 10, 20, nhe=str(nhe))
            self.assertEqual((ma, kq['ket_luan'], kq['ca_hai']), (0, 'khop', hai))
            ghi([a, b], [])
            ma, kq = goi(K.bo_nhan, str(d), 10, 20, nhe=str(nhe))
            self.assertEqual((ma, kq['ket_luan'], kq['chi_bo_nhan_nhe'], kq['ca_hai']), (1, 'lech', hai, []))
        finally:
            shutil.rmtree(d)


if __name__ == '__main__':
    unittest.main()

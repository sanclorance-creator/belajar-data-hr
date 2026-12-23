"""Data latihan tambahan: API tiruan (JSON), CSV bulanan, eksperimen pelatihan, dan data penjualan toko.

    python sumber/buat_data.py

Semua fiktif. Hasilnya tetap sama setiap dijalankan, supaya angka di materi tidak berubah."""
import json, pathlib, random, sqlite3, zipfile, csv, io, math, datetime as dt
A = pathlib.Path(__file__).resolve().parent.parent
L = A/'latihan'

def api():
    d = L/'api'; d.mkdir(exist_ok=True)
    db = sqlite3.connect(L/'kantor.db'); db.row_factory = sqlite3.Row
    aktif = [dict(r) for r in db.execute("SELECT id, nama, departemen, level, kota, tanggal_masuk FROM karyawan WHERE status = 'Aktif' ORDER BY id")]
    per, total = 50, math.ceil(len(aktif)/50)
    for h in range(1, total+1):
        isi = dict(halaman=h, total_halaman=total, total_data=len(aktif),
                   berikutnya=f'karyawan-{h+1}.json' if h < total else None, data=aktif[(h-1)*per:h*per])
        (d/f'karyawan-{h}.json').write_text(json.dumps(isi, ensure_ascii=False, indent=1), 'utf8')
    P = []
    for r in db.execute("SELECT * FROM rekrutmen WHERE skor_interview_user IS NOT NULL ORDER BY kandidat_id LIMIT 12"):
        P.append(dict(id=r['kandidat_id'], posisi=dict(nama=r['posisi'], departemen=r['departemen']), sumber=r['sumber'],
                      tes=[dict(jenis='psikotes', skor=r['skor_psikotes']), dict(jenis='wawancara', skor=r['skor_interview_user'])],
                      offer=None if r['tgl_offer'] is None else dict(tanggal=r['tgl_offer'], status=r['status_akhir'])))
    (d/'pelamar.json').write_text(json.dumps(dict(diperbarui='2026-12-01', pelamar=P), ensure_ascii=False, indent=1), 'utf8')
    return total, len(P)

def bulanan():
    """Satu CSV per bulan, seperti kiriman dari sistem rekrutmen."""
    db = sqlite3.connect(L/'kantor.db')
    kol = ['kandidat_id', 'posisi', 'departemen', 'sumber', 'tgl_melamar', 'tahap_terakhir', 'status_akhir']
    n = 0
    with zipfile.ZipFile(L/'pelamar-per-bulan.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for (b,) in db.execute("SELECT DISTINCT strftime('%Y-%m', tgl_melamar) FROM rekrutmen ORDER BY 1").fetchall():
            f = io.StringIO(newline=''); w = csv.writer(f); w.writerow(kol)
            R = db.execute(f"SELECT {','.join(kol)} FROM rekrutmen WHERE strftime('%Y-%m', tgl_melamar) = ? ORDER BY tgl_melamar, kandidat_id", (b,)).fetchall()
            w.writerows(R); n += len(R)
            i = zipfile.ZipInfo(f'pelamar/pelamar-{b}.csv', (2026, 12, 1, 8, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, f.getvalue())
    return n

def eksperimen():
    """Pretest-posttest dengan kelompok kontrol, 64 peserta."""
    r = random.Random(2026); R = []
    for i in range(64):
        k = 'pelatihan' if i % 2 == 0 else 'kontrol'
        mampu = r.gauss(0, 1)
        pre = 61 + 8*mampu + r.gauss(0, 4.5) - (1.6 if k == 'pelatihan' else 0)
        post = 63 + 7.5*mampu + r.gauss(0, 5) + (7.2 if k == 'pelatihan' else 1.0)
        R.append([f'P{i+1:02d}', k, round(min(100, max(0, pre))), round(min(100, max(0, post)))])
    with open(L/'eksperimen-pelatihan.csv', 'w', newline='', encoding='utf8') as f:
        w = csv.writer(f); w.writerow(['peserta', 'kelompok', 'pretest', 'posttest']); w.writerows(R)
    return len(R)

def proyek():
    """Contoh proyek akhir Python, siap dijalankan."""
    P = A/'sumber/proyek-sdm'; isi = sorted(f for f in P.rglob('*') if f.is_file() and '__pycache__' not in f.parts and '.pytest_cache' not in f.parts)
    with zipfile.ZipFile(L/'proyek-sdm.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for f, nama in [(f, f.relative_to(P).as_posix()) for f in isi] + [(L/'kantor.db', 'data/mentah/kantor.db')]:
            i = zipfile.ZipInfo('proyek-sdm/'+nama, (2026, 12, 1, 8, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, f.read_bytes())
    return len(isi) + 1

if __name__ == '__main__':
    print('api', api()); print('pelamar bulanan', bulanan()); print('eksperimen', eksperimen()); print('proyek', proyek())

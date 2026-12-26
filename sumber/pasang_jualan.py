"""Menyalin jualan/ ke halaman depan repo SantosaAcademy: python sumber/pasang_jualan.py <folder repo SantosaAcademy>"""
import shutil, sys
from pathlib import Path

ASAL = Path(__file__).resolve().parent.parent/'jualan'
TUJUAN = Path(sys.argv[1]).resolve()
DAFTAR = TUJUAN/'.situs-jualan.txt'
assert (TUJUAN/'CNAME').read_text().strip() == 'santosaacademy.online', f'{TUJUAN} bukan repo SantosaAcademy'
assert '"https://santosaacademy.online/"' in (ASAL/'index.html').read_text('utf8'), 'jualan/ dibangun untuk alamat lain, jalankan sumber/bangun.py dulu'

# _headers dan _redirects hanya dibaca Cloudflare
baru = {f.relative_to(ASAL).as_posix() for f in ASAL.rglob('*') if f.is_file()} - {'_headers', '_redirects'}
lama = set(DAFTAR.read_text('utf8').split('\n')) - {''} if DAFTAR.exists() else set()
milik_lain = sorted(f for f in baru - lama if (TUJUAN/f).exists())
assert not milik_lain, f'sudah dipakai halaman lain di repo itu: {milik_lain}'
for f in lama - baru: (TUJUAN/f).unlink(missing_ok=True)
for f in baru:
    (TUJUAN/f).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ASAL/f, TUJUAN/f)
DAFTAR.write_text('\n'.join(sorted(baru))+'\n', 'utf8')
print(len(baru), 'file dipasang,', len(lama - baru), 'dihapus')

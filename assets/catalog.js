// Katalog halaman & kuis. Dipakai bersama oleh build.mjs (Node) dan kode browser.
// URUTAN TIDAK BOLEH DIUBAH: Kunci Progres v1 menyimpan progres berdasarkan posisi di daftar ini.
// Kalau menambah halaman/kuis baru, tambahkan di AKHIR daftar dan naikkan versi format kode.

export const PAGES = [
  { slug: '00-mulai-di-sini', code: '00', track: 'mulai', title: 'Panduan belajar', minutes: 10 },
  { slug: 'da-01-apa-itu-data-analyst', code: 'DA-01', track: 'da', title: 'Apa itu data analyst', minutes: 35 },
  { slug: 'da-02-excel-fondasi', code: 'DA-02', track: 'da', title: 'Fondasi Excel', minutes: 60 },
  { slug: 'da-03-excel-rumus-inti', code: 'DA-03', track: 'da', title: 'Rumus inti', minutes: 75 },
  { slug: 'da-04-excel-lookup-tanggal-teks', code: 'DA-04', track: 'da', title: 'Lookup, tanggal, teks', minutes: 75 },
  { slug: 'da-05-excel-data-cleaning', code: 'DA-05', track: 'da', title: 'Data cleaning', minutes: 90 },
  { slug: 'da-06-excel-pivottable', code: 'DA-06', track: 'da', title: 'PivotTable', minutes: 75 },
  { slug: 'da-07-excel-visualisasi-dashboard', code: 'DA-07', track: 'da', title: 'Visualisasi & dashboard', minutes: 90 },
  { slug: 'da-08-statistik-untuk-analis', code: 'DA-08', track: 'da', title: 'Statistik untuk analis', minutes: 75 },
  { slug: 'da-09-langkah-berikutnya', code: 'DA-09', track: 'da', title: 'Langkah berikutnya', minutes: 40 },
  { slug: 'hr-01-peta-dunia-hr', code: 'HR-01', track: 'hr', title: 'Peta dunia HR', minutes: 40 },
  { slug: 'hr-02-rekrutmen-dan-seleksi', code: 'HR-02', track: 'hr', title: 'Rekrutmen & seleksi', minutes: 60 },
  { slug: 'hr-03-onboarding-dan-pengembangan', code: 'HR-03', track: 'hr', title: 'Onboarding & pengembangan', minutes: 50 },
  { slug: 'hr-04-manajemen-kinerja', code: 'HR-04', track: 'hr', title: 'Manajemen kinerja', minutes: 55 },
  { slug: 'hr-05-kompensasi-dan-aturan-ketenagakerjaan', code: 'HR-05', track: 'hr', title: 'Kompensasi & aturan kerja', minutes: 70 },
  { slug: 'hr-06-engagement-dan-hubungan-karyawan', code: 'HR-06', track: 'hr', title: 'Engagement & hubungan karyawan', minutes: 60 },
  { slug: 'hr-07-people-analytics', code: 'HR-07', track: 'hr', title: 'People analytics: studi kasus', minutes: 120 },
  { slug: 'hr-08-karier-dan-portofolio', code: 'HR-08', track: 'hr', title: 'Karier & portofolio', minutes: 45 },
  { slug: 'kunci-jawaban', code: 'KJ', track: 'ref', title: 'Kunci jawaban', minutes: 0 },
];

// Satu kuis (10 soal ABCD) per modul DA & HR. id kuis = 5 karakter awal slug.
export const QUIZZES = PAGES.filter((p) => p.track === 'da' || p.track === 'hr').map((p) => ({
  id: p.slug.slice(0, 5),
  slug: p.slug,
  code: p.code,
  title: p.title,
}));

export const QUESTIONS_PER_QUIZ = 10;
export const EXAM_QUESTION_COUNT = 30;
export const STORAGE_KEY = 'bdh:progress:v1';

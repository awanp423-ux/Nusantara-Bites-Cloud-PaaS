# Langkah Final Deploy dan Pengumpulan

## 1. Login GitHub

Buka tab GitHub yang sudah dibuka, login dengan akun milik Anda, lalu aktifkan 2FA jika diminta.

Buat repository bernama `AwanP1714`, kosong tanpa README/license karena commit lokal sudah ada.

Setelah repository dibuat, jalankan satu per satu:

```powershell
& 'C:\Program Files\Git\bin\git.exe' remote add origin https://github.com/AwanP1714/AwanP1714.git
& 'C:\Program Files\Git\bin\git.exe' branch -M main
& 'C:\Program Files\Git\bin\git.exe' push -u origin main
```

Jika repository name berbeda, ganti URL GitHub.

## 2. Login dan import Vercel

1. Buka tab Vercel yang sudah dibuka dan login menggunakan akun GitHub yang sama.
2. Pilih **Add New → Project**.
3. Import repository `AwanP1714`.
4. Framework: Next.js.
5. Klik Deploy.

## 3. Hubungkan Postgres Marketplace

1. Buka project Vercel → **Storage**.
2. Pilih **Marketplace** → Neon atau Supabase.
3. Buat database dan **Connect Project**.
4. Redeploy project setelah database terhubung.

## 4. Preview deployment

1. Buat branch: `git checkout -b update-katalog-preview`
2. Ubah teks kecil pada aplikasi, misalnya tagline.
3. Commit dan push branch.
4. Buka Vercel → Deployments dan salin URL Preview.
5. Setelah diverifikasi, merge branch ke main melalui GitHub.

## 5. Pengujian wajib

- `/` menampilkan nama dan NIM.
- Tambah satu produk; produk muncul di daftar.
- Redeploy ulang dan pastikan produk tetap tersimpan.
- `/health` menampilkan `database: connected`.
- Environment Variables berisi DATABASE_URL/POSTGRES_URL tetapi nilainya disamarkan pada screenshot.

## 6. Bukti screenshot

Ambil screenshot yang memperlihatkan nama akun Vercel atau GitHub Anda:

1. Daftar deployment Vercel, minimal satu production dan satu preview.
2. Preview deployment beserta branch-nya.
3. Database Marketplace yang terhubung.
4. Environment Variables dengan semua nilai disamarkan.
5. Halaman aplikasi yang menampilkan data database.
6. Halaman `/health`.

## 7. Finalisasi laporan

Masukkan screenshot ke placeholder pada file HTML `LAPORAN-CC-Vercel-241011700959-Awan-Pratama.html`, lalu ubah URL dan status pada halaman pengujian.

Generate ulang PDF:

```powershell
C:\Progra~1\wkhtmltopdf\bin\wkhtmltopdf.exe --enable-local-file-access C:\temp\laporan.html C:\temp\CC-Vercel-241011700959-Awan-Pratama.pdf
```

Nama PDF wajib: `CC-Vercel-241011700959-Awan-Pratama.pdf`.

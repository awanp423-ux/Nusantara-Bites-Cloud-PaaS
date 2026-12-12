# Nusantara Bites — Cloud Computing / Vercel PaaS

Aplikasi katalog UMKM untuk tugas individu Cloud Computing.

- Nama: Awan Pratama
- NIM: 241011700959
- Mata Kuliah: Cloud Computing

## Teknologi

- Next.js App Router
- React
- Tailwind CSS
- PostgreSQL dari Vercel Marketplace
- Hosting PaaS Vercel

## Menjalankan lokal

```powershell
npm install
npm run dev
```

Buka `http://localhost:3000` dan `http://localhost:3000/health`.

## Konfigurasi database

Tambahkan database PostgreSQL melalui Storage/Marketplace pada dashboard Vercel, lalu hubungkan ke proyek. Gunakan environment variable yang disediakan Marketplace, misalnya `DATABASE_URL`, `POSTGRES_URL`, atau `POSTGRES_PRISMA_URL`. Jangan menulis credential di source code atau mengunggahnya ke GitHub.

Tabel `products` dibuat otomatis saat aplikasi dijalankan.

## Halaman

- `/` — katalog, form tambah produk, dan daftar produk tersimpan
- `/health` — pemeriksaan status koneksi database, nama, dan NIM

## Keamanan

Jangan commit `.env.local`, connection string, password, atau credential apa pun. File `.env.example` hanya berisi nama variabel kosong.

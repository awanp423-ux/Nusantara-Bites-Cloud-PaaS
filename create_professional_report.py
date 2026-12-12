from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
from pathlib import Path

OUT = Path(r"C:\Users\Hype AMD\Downloads\CC-Vercel-241011700959-Awan-Pratama.docx")
ASSETS = Path(r"C:\Users\Hype AMD\Downloads\tgs_cloud_awan\report-assets")

GREEN = "245B45"
GOLD = "E69B3C"
LIGHT = "F7FAF8"
DARK = "26332D"


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_cell_text(cell, text, bold=False, color=None):
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(9)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = paragraph.add_run("Halaman ")
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    paragraph._p.append(fld)


def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)


def add_picture(doc, filename, caption, width=6.55):
    path = ASSETS / filename
    if not path.exists():
        p = doc.add_paragraph(f"[Screenshot tidak ditemukan: {filename}] ", style="Caption")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    r.add_picture(str(path), width=Inches(width))
    c = doc.add_paragraph(caption, style="Caption")
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.65)
section.bottom_margin = Inches(0.65)
section.left_margin = Inches(0.72)
section.right_margin = Inches(0.72)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10)
styles["Normal"].font.color.rgb = RGBColor.from_string(DARK)
styles["Normal"].paragraph_format.space_after = Pt(5)

for name, size, color in [("Title", 30, GREEN), ("Heading 1", 19, GREEN), ("Heading 2", 13, "9A672F")]:
    styles[name].font.name = "Aptos Display"
    styles[name].font.size = Pt(size)
    styles[name].font.bold = True
    styles[name].font.color.rgb = RGBColor.from_string(color)

styles["Caption"].font.name = "Aptos"
styles["Caption"].font.size = Pt(8.5)
styles["Caption"].font.italic = True
styles["Caption"].font.color.rgb = RGBColor.from_string("66736C")

# Header/footer
header = section.header.paragraphs[0]
header.text = "TUGAS INDIVIDU CLOUD COMPUTING — NUSANTARA BITES"
header.style = styles["Caption"]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
footer = section.footer.paragraphs[0]
add_page_number(footer)

# Cover
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.space_after = Pt(20)
r = p.add_run("CLOUD COMPUTING · PaaS DEPLOYMENT")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor.from_string(GREEN)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Nusantara Bites")
r.bold = True
r.font.name = "Aptos Display"
r.font.size = Pt(34)
r.font.color.rgb = RGBColor.from_string(GREEN)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Laporan Implementasi dan Deployment Aplikasi Web di Vercel")
r.font.size = Pt(18)
r.font.color.rgb = RGBColor.from_string(DARK)

doc.add_paragraph("\n")
t = doc.add_table(rows=6, cols=2)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.style = "Table Grid"
for i, (a, b) in enumerate([
    ("Nama", "Awan Pratama"),
    ("NIM", "241011700959"),
    ("Program Studi", "Sistem Informasi"),
    ("Mata Kuliah", "Cloud Computing"),
    ("Tema", "Katalog UMKM Nusantara Bites"),
    ("Tanggal", "12 Desember 2026"),
]):
    set_cell_text(t.cell(i,0),a,True,GREEN)
    set_cell_text(t.cell(i,1),b)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(24)
r = p.add_run("Dokumen final berisi implementasi, bukti autentik, pengujian, preview, keamanan, analisis PaaS/IaaS, dan refleksi.")
r.font.size = Pt(10)
r.font.color.rgb = RGBColor.from_string("66736C")
doc.add_page_break()

# Table of contents
doc.add_heading("Daftar Isi", level=1)
p = doc.add_paragraph()
run = p.add_run()
fldChar = OxmlElement("w:fldChar"); fldChar.set(qn("w:fldCharType"), "begin")
instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve"); instrText.text = 'TOC \\o "1-2" \\h \\z \\u'
fldChar2 = OxmlElement("w:fldChar"); fldChar2.set(qn("w:fldCharType"), "separate")
fldChar3 = OxmlElement("w:fldChar"); fldChar3.set(qn("w:fldCharType"), "end")
run._r.append(fldChar); run._r.append(instrText); run._r.append(fldChar2); run._r.append(fldChar3)

doc.add_heading("Ringkasan Akses", level=2)
table = doc.add_table(rows=3, cols=2)
table.style = "Table Grid"
entries = [
    ("Produksi", "https://nusantara-bites-cloud-paas.vercel.app"),
    ("Preview", "https://nusantara-bites-cloud-paas-cp8m5c0xa-awanp423-ux.vercel.app"),
    ("Repository", "https://github.com/awanp423-ux/Nusantara-Bites-Cloud-PaaS"),
]
for i,(a,b) in enumerate(entries):
    set_cell_text(table.cell(i,0),a,True,GREEN)
    set_cell_text(table.cell(i,1),b)
doc.add_paragraph("Seluruh screenshot diambil dari proses aktual pada akun awanp423-ux. Credential dan nilai rahasia tidak ditampilkan atau telah disamarkan.")
doc.add_page_break()

# Section 1

doc.add_heading("1. Identitas, Tujuan, dan Ringkasan", level=1)
doc.add_heading("1.1 Identitas Tugas", level=2)
t = doc.add_table(rows=7, cols=2); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,(a,b) in enumerate([
("Mata kuliah","Cloud Computing"),("Program Studi","Sistem Informasi"),("Sifat","Tugas Individu"),("Nama","Awan Pratama"),("NIM","241011700959"),("Tema","Nusantara Bites"),("Platform","Vercel Paket Hobby")]):
    set_cell_text(t.cell(i,0),a,True,GREEN); set_cell_text(t.cell(i,1),b)
set_repeat_table_header(t.rows[0])

doc.add_heading("1.2 Tujuan Pembelajaran", level=2)
for item in [
"Menerapkan deployment aplikasi web langsung dari repository GitHub.",
"Menggunakan deployment otomatis dan preview deployment.",
"Menghubungkan aplikasi Next.js dengan PostgreSQL terkelola.",
"Mengelola credential melalui environment variable Vercel.",
"Membedakan tanggung jawab PaaS dan IaaS.",
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("1.3 Ringkasan Implementasi", level=2)
doc.add_paragraph("Nusantara Bites adalah katalog UMKM yang memungkinkan pengguna menambah nama produk, harga, dan kategori. Data disimpan pada PostgreSQL Neon dan ditampilkan kembali pada halaman katalog. Aplikasi juga menyediakan endpoint /health untuk memverifikasi status koneksi database.")
add_picture(doc,"vercel-production-app-connected.png","Gambar 1. Halaman produksi Nusantara Bites yang menampilkan identitas mahasiswa.")
doc.add_page_break()

# Section 2

doc.add_heading("2. Tinjauan Aplikasi dan Arsitektur", level=1)
doc.add_heading("2.1 Arsitektur Sistem", level=2)
t=doc.add_table(rows=4,cols=3); t.style="Table Grid"
for j,h in enumerate(["Lapisan","Teknologi","Fungsi"]): set_cell_text(t.cell(0,j),h,True,"FFFFFF"); shade(t.cell(0,j),GREEN)
set_repeat_table_header(t.rows[0])
for i,row in enumerate([
("Frontend","Next.js/React/Tailwind","Form, identitas mahasiswa, dan katalog"),("Backend","Next.js Server Actions","Validasi input dan operasi database"),("Database","Neon PostgreSQL","Menyimpan tabel products")
],1):
    for j,x in enumerate(row): set_cell_text(t.cell(i,j),x)

doc.add_heading("2.2 Alur Tambah Produk", level=2)
for item in ["Pengguna mengisi nama, harga, dan kategori.","Server Action membaca dan memvalidasi FormData.","Aplikasi mendapatkan DATABASE_URL dari environment Vercel.","Aplikasi memastikan tabel products tersedia.","Data disimpan menggunakan query parameterized.","Revalidation memperbarui daftar produk."]:
    doc.add_paragraph(item, style="List Number")

doc.add_heading("2.3 Endpoint Health Check", level=2)
p=doc.add_paragraph(); r=p.add_run('GET /health'); r.bold=True; r.font.color.rgb=RGBColor.from_string(GREEN)
doc.add_paragraph("Route handler menjalankan query SELECT 1 pada PostgreSQL. Bila koneksi tersedia, respons JSON berstatus healthy dan database connected. Bila environment database belum tersedia, endpoint mengembalikan status warning atau disconnected.")
doc.add_page_break()

# 3 GitHub
doc.add_heading("3. Persiapan Lingkungan dan Repository GitHub", level=1)
for item in ["Membuat proyek Next.js dengan TypeScript dan Tailwind CSS.","Memasang dependency postgres.","Menginisialisasi Git dan membuat commit awal.","Autentikasi GitHub menggunakan GitHub CLI device flow.","Membuat repository Nusantara-Bites-Cloud-PaaS secara publik.","Menjadikan main sebagai branch produksi.","Membuat branch preview-katalog untuk pengujian terpisah."]:
    doc.add_paragraph(item, style="List Number")
add_picture(doc,"github-vercel-app-install.png","Gambar 2. Integrasi Vercel pada akun GitHub.",6.55)
add_picture(doc,"github-vercel-repo-selected.png","Gambar 3. Repository Nusantara-Bites-Cloud-PaaS dipilih untuk integrasi.",6.55)
doc.add_page_break()

# 4 implementation
doc.add_heading("4. Implementasi Aplikasi Next.js", level=1)
t=doc.add_table(rows=7,cols=2); t.style="Table Grid"
for i,(a,b) in enumerate([("app/page.tsx","Beranda, form produk, daftar database"),("app/health/route.ts","Endpoint pemeriksaan database"),("app/globals.css","Gaya global dan Tailwind"),("next.config.ts","Konfigurasi Next.js"),(".env.example","Nama environment variable tanpa secret"),("README.md","Dokumentasi penggunaan")]):
    set_cell_text(t.cell(i,0),a,True,GREEN); set_cell_text(t.cell(i,1),b)
doc.add_heading("4.1 Bagian Kode Database", level=2)
p=doc.add_paragraph(); p.add_run("function getConnectionString() {\n  return process.env.DATABASE_URL\n    || process.env.POSTGRES_URL\n    || process.env.POSTGRES_PRISMA_URL;\n}\n\nawait sql`create table if not exists products (...)`;\nawait sql`insert into products (name, price, category) values (...)`;", style=None)
add_picture(doc,"aplikasi.png","Gambar 4. Implementasi tampilan lokal Nusantara Bites.",6.55)
doc.add_page_break()

# 5 deployment
doc.add_heading("5. Deployment Produksi ke Vercel", level=1)
for item in ["Masuk ke Vercel dengan akun awanp423-ux.","Memulai New Project.","Memasukkan repository GitHub.","Memilih framework Next.js yang dideteksi otomatis.","Menjalankan build dan deployment production.","Mengaktifkan domain *.vercel.app."]:
    doc.add_paragraph(item, style="List Number")
add_picture(doc,"vercel-new-project.png","Gambar 5. Halaman konfigurasi New Project Vercel.",6.55)
doc.add_heading("5.1 Informasi URL", level=2)
t=doc.add_table(rows=2,cols=2); t.style="Table Grid"
set_cell_text(t.cell(0,0),"Produksi",True,GREEN); set_cell_text(t.cell(0,1),"https://nusantara-bites-cloud-paas.vercel.app")
set_cell_text(t.cell(1,0),"Deployment",True,GREEN); set_cell_text(t.cell(1,1),"https://nusantara-bites-cloud-paas-cclnppjyy-awanp423-ux.vercel.app")
add_picture(doc,"vercel-dashboard-production.png","Gambar 6. Dashboard produksi Vercel.",6.55)
doc.add_page_break()

# 6 neon
doc.add_heading("6. Integrasi Database Neon PostgreSQL", level=1)
for item in ["Buka Vercel Marketplace pada bagian Storage/Integrations.","Pilih Neon sebagai penyedia PostgreSQL.","Pilih Create New Neon Account.","Setujui Terms of Service dan Privacy Policy.","Pilih team, region, dan paket Free.","Buat resource neon-erin-bell.","Hubungkan resource ke project nusantara-bites-cloud-paas.","Izinkan environment Production dan Preview."]:
    doc.add_paragraph(item, style="List Number")
add_picture(doc,"neon-marketplace-page.png","Gambar 7. Integrasi Neon pada Vercel Marketplace.",6.55)
add_picture(doc,"neon-plan-region.png","Gambar 8. Pemilihan region Washington, D.C. (East) dan paket Free.",6.55)
doc.add_page_break()

# 7 test
doc.add_heading("7. Pengujian Produk dan Health Check", level=1)
add_picture(doc,"vercel-production-health-connected.png","Gambar 9. Endpoint /health mengembalikan status database connected.",6.55)
t=doc.add_table(rows=3,cols=2); t.style="Table Grid"
set_cell_text(t.cell(0,0),"Respons status",True,GREEN); set_cell_text(t.cell(0,1),'{"status":"healthy","database":"connected"}')
set_cell_text(t.cell(1,0),"Nama",True,GREEN); set_cell_text(t.cell(1,1),"Awan Pratama")
set_cell_text(t.cell(2,0),"NIM",True,GREEN); set_cell_text(t.cell(2,1),"241011700959")

doc.add_heading("7.1 Skenario Pengujian", level=2)
t=doc.add_table(rows=6,cols=4); t.style="Table Grid"
for j,h in enumerate(["No","Tindakan","Hasil","Status"]): set_cell_text(t.cell(0,j),h,True,"FFFFFF"); shade(t.cell(0,j),GREEN)
set_repeat_table_header(t.rows[0])
for i,row in enumerate([("1","Buka produksi","Halaman tampil","Berhasil"),("2","Isi Kue Lapis Legit","Nama diterima","Berhasil"),("3","Isi Rp35.000","Harga disimpan","Berhasil"),("4","Tekan Simpan","Produk ditampilkan","Berhasil"),("5","Buka /health","Database connected","Berhasil")],1):
    for j,x in enumerate(row): set_cell_text(t.cell(i,j),x)
add_picture(doc,"vercel-production-product-added.png","Gambar 10. Kue Lapis Legit tersimpan dan ditampilkan kembali.",6.55)
doc.add_page_break()

# 8 preview
doc.add_heading("8. Preview Deployment pada Branch Terpisah", level=1)
for item in ["Branch main dijadikan branch produksi.","Branch preview-katalog dibuat sebagai perubahan terpisah.","Perubahan dikirim ke GitHub.","Vercel membuat URL preview deployment.","Preview diuji untuk aplikasi dan endpoint health.","Perubahan digabung ke main setelah pengujian."]:
    doc.add_paragraph(item, style="List Number")
t=doc.add_table(rows=3,cols=2); t.style="Table Grid"
set_cell_text(t.cell(0,0),"Branch",True,GREEN); set_cell_text(t.cell(0,1),"preview-katalog")
set_cell_text(t.cell(1,0),"Preview",True,GREEN); set_cell_text(t.cell(1,1),"https://nusantara-bites-cloud-paas-cp8m5c0xa-awanp423-ux.vercel.app")
set_cell_text(t.cell(2,0),"Health",True,GREEN); set_cell_text(t.cell(2,1),"healthy, database connected")
add_picture(doc,"vercel-preview-app.png","Gambar 11. Tampilan aplikasi pada preview deployment.",6.55)
add_picture(doc,"vercel-preview-health.png","Gambar 12. Health check pada preview deployment.",6.55)
doc.add_page_break()

# 9 security
doc.add_heading("9. Environment Variable dan Keamanan", level=1)
t=doc.add_table(rows=5,cols=3); t.style="Table Grid"
for j,h in enumerate(["Variabel","Fungsi","Lokasi"]): set_cell_text(t.cell(0,j),h,True,"FFFFFF"); shade(t.cell(0,j),GREEN)
set_repeat_table_header(t.rows[0])
for i,row in enumerate([("DATABASE_URL","Koneksi utama","Vercel Environment"),("POSTGRES_URL","Alternatif pooling","Vercel Environment"),("POSTGRES_URL_NO_SSL","Parameter khusus","Vercel Environment"),("POSTGRES_PRISMA_URL","Alternatif Prisma","Vercel Environment")],1):
    for j,x in enumerate(row): set_cell_text(t.cell(i,j),x)
add_picture(doc,"vercel-environment-variables.png","Gambar 13. Halaman Environment Variables Vercel; semua nilai credential disamarkan.",6.55)
for item in ["Tidak menulis credential pada source code.","Tidak mengunggah file .env berisi secret ke GitHub.","Menggunakan environment variable dari Vercel/Neon.","Menyamarkan nilai rahasia pada screenshot.","Repository tidak menyertakan token atau password."]:
    doc.add_paragraph(item, style="List Bullet")
doc.add_page_break()

# 10 comparison
doc.add_heading("10. Perbandingan PaaS dan IaaS", level=1)
t=doc.add_table(rows=7,cols=3); t.style="Table Grid"
for j,h in enumerate(["Aspek","PaaS — Vercel","IaaS — VM UTS"]): set_cell_text(t.cell(0,j),h,True,"FFFFFF"); shade(t.cell(0,j),GREEN)
set_repeat_table_header(t.rows[0])
rows=[("Langkah deploy","Push GitHub, build/deploy otomatis","Provisi VM, OS, server, firewall, aplikasi"),("Waktu","Lebih cepat","Lebih lama"),("Tanggung jawab","Penyedia platform; pengguna kode/data","Pengguna mengelola VM, OS, runtime, backup"),("Biaya","Hobby gratis, batas pemakaian","VM, storage, bandwidth, IP, backup"),("Lokasi data","Region Neon yang dipilih","Region/zone VM dan disk"),("Skala operasional","Minim pengelolaan infrastruktur","Kontrol lebih tinggi namun operasional lebih berat")]
for i,row in enumerate(rows,1):
    for j,x in enumerate(row): set_cell_text(t.cell(i,j),x)
doc.add_heading("10.1 Analisis Pengalaman Nyata", level=2)
doc.add_paragraph("Pada tugas IaaS, mahasiswa mengelola VM dan lapisan server secara langsung. Pada tugas Vercel, push ke GitHub memicu build dan deployment sehingga platform menangani runtime, jaringan deployment, dan sebagian operasional infrastruktur. Database dipisahkan sebagai layanan terkelola melalui Neon. Dengan demikian PaaS mengurangi pekerjaan operasional, tetapi pengguna tetap bertanggung jawab atas source code, environment, integrasi, dan data.")
doc.add_page_break()

# 11 reflection
doc.add_heading("11. Refleksi dan Rekomendasi UMKM", level=1)
doc.add_heading("11.1 Kapan Memilih PaaS", level=2)
doc.add_paragraph("UMKM sebaiknya memilih PaaS untuk katalog, reservasi, landing page, atau aplikasi yang harus diluncurkan cepat dengan tim kecil dan anggaran terbatas. PaaS mengurangi beban server, patching, build, dan deployment.")
doc.add_heading("11.2 Kapan Memilih IaaS", level=2)
doc.add_paragraph("IaaS lebih sesuai apabila UMKM membutuhkan OS atau software khusus, kendali jaringan mendalam, integrasi legacy, konfigurasi tingkat VM, atau kepatuhan lokasi data yang tidak tersedia pada PaaS.")
doc.add_heading("11.3 Evaluasi Ketentuan", level=2)
t=doc.add_table(rows=7,cols=4); t.style="Table Grid"
for j,h in enumerate(["No","Ketentuan","Status","Bukti"]): set_cell_text(t.cell(0,j),h,True,"FFFFFF"); shade(t.cell(0,j),GREEN)
set_repeat_table_header(t.rows[0])
for i,row in enumerate([("1","Repository GitHub","Terpenuhi","Repository dan branch"),("2","Domain *.vercel.app","Terpenuhi","URL produksi"),("3","Preview branch","Terpenuhi","URL preview"),("4","Database terhubung","Terpenuhi","Neon dan health"),("5","Environment variable","Terpenuhi","Screenshot tersamarkan"),("6","Nama dan NIM","Terpenuhi","Header dan footer")],1):
    for j,x in enumerate(row): set_cell_text(t.cell(i,j),x)
doc.add_page_break()

# 12 closing
doc.add_heading("12. Kesimpulan dan Checklist Pengumpulan", level=1)
doc.add_heading("12.1 Kesimpulan Akhir", level=2)
doc.add_paragraph("Aplikasi Nusantara Bites berhasil dideploy ke Vercel dengan database Neon PostgreSQL. Pengujian membuktikan bahwa aplikasi dapat menambah dan menampilkan produk, endpoint /health menunjukkan database connected, preview deployment dibuat pada branch terpisah, dan perubahan dapat digabung ke branch main. Dokumentasi mencakup bukti proses dari repository GitHub, dashboard Vercel, integrasi Neon, environment variable, aplikasi produksi, produk database, serta preview.")
doc.add_heading("12.2 Checklist Luaran LMS", level=2)
t=doc.add_table(rows=7,cols=2); t.style="Table Grid"
for i,(a,b) in enumerate([("URL produksi *.vercel.app","Siap"),("URL preview deployment","Siap"),("Repository GitHub publik","Siap"),("Laporan PDF/DOCX","Siap"),("Screenshot aplikasi dan /health","Siap"),("Screenshot dashboard/database/env","Siap")]):
    set_cell_text(t.cell(i,0),a); set_cell_text(t.cell(i,1),b,True,GREEN)

doc.add_heading("12.3 Lampiran URL Penting", level=2)
t=doc.add_table(rows=4,cols=2); t.style="Table Grid"
for i,(a,b) in enumerate([("Produksi","https://nusantara-bites-cloud-paas.vercel.app"),("Preview","https://nusantara-bites-cloud-paas-cp8m5c0xa-awanp423-ux.vercel.app"),("Health","https://nusantara-bites-cloud-paas.vercel.app/health"),("Repository","https://github.com/awanp423-ux/Nusantara-Bites-Cloud-PaaS")]):
    set_cell_text(t.cell(i,0),a,True,GREEN); set_cell_text(t.cell(i,1),b)

doc.add_paragraph("Nama berkas: CC-Vercel-241011700959-Awan-Pratama.pdf", style="Caption")
doc.add_paragraph("Nama berkas Word: CC-Vercel-241011700959-Awan-Pratama.docx", style="Caption")

# Add core properties
doc.core_properties.title = "CC-Vercel-241011700959-Awan-Pratama"
doc.core_properties.subject = "Laporan Tugas Individu Cloud Computing – Deploy PaaS Vercel"
doc.core_properties.author = "Awan Pratama"
doc.core_properties.keywords = "Cloud Computing, Vercel, PaaS, Neon, PostgreSQL, Next.js"

doc.save(OUT)
print(str(OUT))

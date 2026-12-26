# Panduan memakai semua skill

Cara memilih, meminta, dan menilai hasil dari enam skill Dream Team. Cara memasangnya ada di [USAGE.md](USAGE.md).

Daftar isi: [Pilih skill](#pilih-skill) · [Cara memanggil](#cara-memanggil) · [tech-oracle](#1-tech-oracle) · [plan-commander](#2-plan-commander) · [design-maestro](#3-design-maestro) · [backend-guardian](#4-backend-guardian) · [frontend-crafter](#5-frontend-crafter) · [bug-hunter](#6-bug-hunter) · [Contoh gabungan](#contoh-gabungan) · [Tips](#tips) · [Kalau ada masalah](#kalau-ada-masalah)

## Pilih skill

| Kamu ingin | Pakai |
|---|---|
| Bertanya teknologi apa yang cocok, atau membahas ide bisnis | `tech-oracle` |
| Membuat fitur atau aplikasi yang menyentuh banyak bagian | `plan-commander` |
| Membuat atau memperbaiki tampilan, logo, warna | `design-maestro` |
| Membuat API, database, login, pembayaran | `backend-guardian` |
| Mengubah desain menjadi kode, membuat halaman | `frontend-crafter` |
| Mengecek aplikasi yang sudah jadi | `bug-hunter` |
| Mencari penyebab error di server | `backend-guardian` |
| Mencari penyebab tampilan rusak atau lambat | `frontend-crafter` |

Dua yang sering tertukar:
- **`design-maestro` atau `frontend-crafter`?** Yang pertama menentukan tampilannya, yang kedua membuat kodenya.
- **`bug-hunter` atau `backend-guardian`?** Yang pertama menguji aplikasi yang sedang berjalan dan melaporkan bug. Yang kedua mencari penyebabnya di kode dan memperbaikinya.

## Cara memanggil

| Alat | Cara |
|---|---|
| Claude Code, Antigravity App dan CLI | `/nama-skill` lalu permintaanmu |
| Gemini CLI | "Pakai skill nama-skill untuk ...", lalu setujui saat diminta |
| Aplikasi Claude, Antigravity IDE | Sebut nama skill di dalam permintaan |

Skill juga bisa terpilih sendiri dari isi permintaan. Sebut namanya kalau ingin pasti. Kamu bebas menulis dalam bahasa Indonesia.

Contoh di bawah memakai bentuk `/nama-skill`.

## 1. tech-oracle

Konsultan teknologi. Membantu mengambil keputusan dan **tidak menulis kode**.

```
/tech-oracle Laravel atau Go untuk aplikasi kasir 3 cabang?
/tech-oracle aku punya usaha laundry, nota sering hilang. enaknya dibuatkan apa?
/tech-oracle aku mau jual aplikasi absensi untuk sekolah. idenya layak tidak?
/tech-oracle aplikasi ini perlu ditulis ulang atau cukup diperbaiki?
```

**Sebutkan:** cara kerja usahamu sekarang, jumlah pengguna, anggaran, dan siapa yang akan merawat aplikasinya.

**Yang kamu dapat:** jawaban langsung untuk pertanyaan singkat, atau ringkasan solusi untuk pembahasan bisnis: masalah utama, versi pertama, yang ditunda, teknologi, dan risikonya.

**Perlu tahu:** skill ini bisa menyarankan untuk tidak membuat aplikasi kalau spreadsheet atau layanan yang sudah ada sudah cukup.

## 2. plan-commander

Menyusun rencana dulu, menunggu persetujuanmu, baru mengerjakan bertahap.

```
/plan-commander fitur jemput-antar dengan pembayaran online
/plan-commander pindahkan login lama ke login Google
/plan-commander lanjutkan rencana di docs/plans/jemput-antar.md
```

**Sebutkan:** hasil akhir yang diinginkan, batas waktu, dan hal yang tidak boleh berubah.

**Yang kamu dapat:** file rencana di `docs/plans/` berisi tahapan, risiko, dan cara membuktikan tiap tugas selesai.

**Cara menyetujui:**

| Kamu menjawab | Yang terjadi |
|---|---|
| "Setuju, kerjakan" | Mulai mengerjakan tahap pertama |
| "Kenapa pakai cara ini?" | Dijelaskan, belum mulai |
| "Tahap 2 dihapus saja" | Rencana diperbaiki, lalu minta persetujuan lagi |

**Perlu tahu:** persetujuan rencana tidak termasuk hal yang sulit dibatalkan, seperti menghapus data atau rilis ke server produksi. Itu ditanyakan terpisah. Untuk perubahan kecil, skill ini tidak perlu dipakai.

## 3. design-maestro

Desainer untuk web, aplikasi HP, dan logo, dengan hasil yang tidak terasa buatan AI.

```
/design-maestro desain beranda untuk bengkel sepeda, pengunjung kebanyakan dari HP
/design-maestro logo untuk laundry "Pagi", jangan pakai gambar gelembung
/design-maestro kritik desain dashboard ini, jangan diubah dulu
/design-maestro rapikan halaman ini tanpa mengganti warna dan susunannya
```

**Sebutkan:** siapa penggunanya, satu tindakan utama di layar itu, contoh yang disuka beserta alasannya, dan yang tidak diinginkan.

**Yang kamu dapat:** arah desain beserta alasannya, tampilan yang bisa dibuka (atau SVG untuk logo), serta daftar warna dan ukuran untuk dipakai di kode.

**Perlu tahu:** bilang jelas apakah ingin **merapikan** atau **merombak**. Merapikan mempertahankan gaya yang ada, merombak mengganti seluruh tampilannya.

**Cek kontras warna sendiri** (dari folder skill ini, butuh Python 3):

```bash
python3 skills/design-maestro/scripts/contrast.py "#1a1a1a" "#ffffff"
```

Teks biasa perlu minimal 4,5:1, teks besar minimal 3:1.

## 4. backend-guardian

Engineer backend yang menjadikan keamanan data sebagai syarat. Bisa untuk Laravel, Node, Python, Go, Java, .NET, Supabase, Firebase, dan lainnya.

```
/backend-guardian buat API pesanan: tambah, lihat, batalkan
/backend-guardian periksa keamanan endpoint pembayaran
/backend-guardian query laporan bulanan butuh 20 detik, cari penyebabnya
/backend-guardian pesanan kadang tercatat dua kali, cari akar masalahnya
```

**Sebutkan:** siapa yang boleh melakukan apa, aturan bisnisnya, dan pesan error lengkap kalau ada yang rusak.

**Yang kamu dapat:** kode beserta tesnya, dan tabel hasil pengecekan: lolos, gagal, atau belum dijalankan. Untuk pemeriksaan, kamu mendapat daftar temuan dari yang paling berbahaya.

**Perlu tahu:** saat ada bug, skill ini mencari penyebabnya dulu sebelum mengubah kode. Hapus kata sandi, token, dan data pelanggan dari log sebelum menempelkannya.

## 5. frontend-crafter

Mengubah desain menjadi kode yang rapi, cepat, dan nyaman di semua ukuran layar. Bisa untuk React, Next.js, Vue, Svelte, Blade, Flutter, React Native, dan lainnya.

```
/frontend-crafter ubah desain ini jadi halaman, untuk HP dan laptop
/frontend-crafter buat form pendaftaran yang tersambung ke API /api/users
/frontend-crafter halaman produk lambat di HP, cari penyebabnya
/frontend-crafter menu tertutup bagian lain waktu dibuka di HP
```

**Sebutkan:** tautan Figma atau gambar desainnya, API yang dipakai, dan ukuran layar yang penting.

**Yang kamu dapat:** halaman atau komponen, termasuk tampilan saat memuat, kosong, dan gagal, serta hasil pengecekannya.

**Perlu tahu:** kalau belum ada desain, mulai dari `design-maestro` supaya arah tampilannya jelas.

## 6. bug-hunter

Penguji yang memakai aplikasi seperti orang sungguhan, termasuk orang yang ceroboh dan yang berniat curang.

```
/bug-hunter cek alur pesan sampai bayar di localhost:3000
/bug-hunter coba jadi kasir curang, cari celah di void dan diskon
/bug-hunter sudah siap rilis belum?
/bug-hunter BUG-03 sudah diperbaiki, tes ulang
```

**Sebutkan:** alamat aplikasi yang sedang berjalan, akun uji untuk tiap peran, dan aturan yang harus selalu benar, misalnya "stok tidak boleh minus".

**Yang kamu dapat:** laporan dengan keputusan siap atau belum, daftar bug beserta langkah dan buktinya, dan bagian yang **belum** diuji.

**Perlu tahu:**
- Aplikasinya harus bisa dijalankan. Kalau hanya ada kode, hasilnya baru berupa dugaan.
- Uji di komputer sendiri atau server uji, bukan di aplikasi yang sedang dipakai pelanggan.
- Pakai mode sandbox untuk pembayaran, dan pastikan email atau SMS tidak terkirim ke orang sungguhan.
- Skill ini melaporkan, tidak langsung memperbaiki. Minta perbaikan secara terpisah.

## Contoh gabungan

### Membuat aplikasi dari nol

```
/tech-oracle usaha laundry 3 cabang, nota sering hilang. enaknya dibuatkan apa?
/plan-commander buat rencana dari solusi tadi
setuju, kerjakan
/bug-hunter cek semua alur sebelum dipakai karyawan
```

Selama mengerjakan, `plan-commander` memakai skill desain, backend, dan frontend sesuai kebutuhan tiap tugas.

### Website sederhana tanpa login

```
/design-maestro buat 2 arah desain untuk website laundry
/frontend-crafter buat halamannya dari arah nomor 2
/bug-hunter cek di HP dan laptop
```

### Menambah satu fitur

```
/plan-commander tambah fitur kode promo
setuju, kerjakan
/bug-hunter coba akali kode promonya
```

### Ada yang rusak

```
/backend-guardian total pesanan salah kalau pakai promo, cari penyebabnya lalu perbaiki
/bug-hunter tes ulang promo dan alur di sekitarnya
```

### Mengecek aplikasi yang sudah ada

```
/backend-guardian audit keamanan, laporkan saja dan jangan ubah kode
/design-maestro kritik tampilan halaman utama
/bug-hunter cek alur yang menyangkut uang
```

## Tips

- **Satu tujuan per permintaan.** "Perbaiki login" lebih baik daripada "perbaiki semuanya".
- **Sebutkan batasnya.** Misalnya "laporkan saja, jangan ubah kode" atau "jangan sentuh halaman harga".
- **Tempel bukti.** Screenshot dan pesan error lengkap lebih membantu daripada "tidak jalan".
- **Baca bagian yang belum dicek.** Skill diminta menuliskan apa yang gagal atau belum dijalankan. Jangan anggap itu sudah aman.
- **Simpan pekerjaan dengan git** sebelum perubahan besar supaya mudah kembali.
- **Jangan tempel kata sandi atau kunci API** ke chat.
- **Hasil AI tetap perlu diperiksa.** Untuk aplikasi yang menyangkut uang, kesehatan, atau data pribadi banyak orang, minta juga pemeriksaan dari ahli.

## Kalau ada masalah

| Masalah | Coba |
|---|---|
| Skill tidak muncul | Mulai ulang alatnya, lalu cek pemasangan di [USAGE.md](USAGE.md) |
| Skill yang terpilih salah | Sebut nama skill di awal permintaan |
| Terlalu banyak bertanya | "Pakai asumsi yang masuk akal, tuliskan asumsinya" |
| Hasilnya terlalu panjang | "Ringkas, sebutkan 3 hal terpenting" |
| Mengubah hal yang tidak diminta | "Kembalikan perubahan di luar [bagian]", lalu sebutkan batasnya |
| Berkali-kali gagal memperbaiki | "Berhenti, jelaskan apa yang sudah kamu tahu tentang penyebabnya" |

# LAPTOPSCOPE — Laptop Price & Specification Analytics

Proyek akademik Pengantar Sains Data (PSD), IPB University. Dashboard berbasis Streamlit untuk eksplorasi harga, spesifikasi, segmentasi dan nilai relatif laptop pada dataset Versus.

## Menjalankan aplikasi

Buka folder utama yang berisi `app.py` di VS Code (bukan folder proyek bersarang). Jika virtual environment sebelumnya masih berfungsi, gunakan environment itu tanpa membuat ulang atau menginstal ulang library.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Jika belum punya environment, contoh instalasi di Windows dengan Python 3.12 (atau gunakan Python 3.14 yang telah berhasil dipakai pada pengujian lokal proyek):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Ganti `-3.12` dengan `-3.14` bila interpreter yang tersedia adalah 3.14. Untuk folder environment bernama `venv`, ganti `.venv` pada perintah dengan `venv`. Buka URL yang ditampilkan terminal melalui Chrome/Edge pada zoom 100%.

## Enam halaman

| Halaman | Isi |
| --- | --- |
| Overview | Gambaran dataset, harga, dan brand |
| Preprocessing & EDA | Kualitas data, distribusi, median harga per brand, korelasi |
| Modeling | K-Means spesifikasi, segmentasi harga, evaluasi |
| Laptop Comparison | Perbandingan dua laptop dan skor relatif |
| Laptop Finder | Filter, pengurutan, rekomendasi dan CSV |
| Key Insights & Recommendations | Sintesis temuan dan keterbatasan |

## Struktur aktif

- `app.py`: konfigurasi, navigasi enam halaman.
- `app_pages/`: modul halaman; halaman analisis lama yang tidak terhubung tetap disimpan sebagai referensi.
- `src/data/`: loader Excel dan preprocessing.
- `src/analysis/`: K-Means dan scoring.
- `src/components/`: layout, navbar, helper.
- `assets/`: global CSS, enam CSS halaman, logo, favicon, ilustrasi.
- `data/raw/Harga_Laptop_dan_Spesifikasi_Versus.xlsx`: sumber data utama.
- `_legacy/`: backup kode awal.
- `laptop-analytics-dashboard/`: proyek bersarang yang sengaja tidak diubah.
- `tests/check_analysis.py`: pengujian fungsi dan HTML, bukan pengujian widget browser.

## Pengujian

```powershell
.\.venv\Scripts\python.exe tests/check_analysis.py
```

Lihat `PHASE_09_TEST_REPORT.md` untuk hasil pengujian, batasannya, serta checklist visual/interaksi yang perlu dilakukan di browser. Gunakan viewport desktop sekitar 1600×840 dan 1366×650 (area halaman browser, bukan resolusi monitor). Pada viewport lebih kecil scrolling boleh terjadi agar isi tidak terpotong.

## Deployment

1. Pastikan aplikasi bekerja di environment lokal. Jalankan `python -m pip check` dan simpan versi dependencies yang benar-benar terpasang (`python -m pip freeze`).
2. Commit/push source aktif, `requirements.txt`, folder `.streamlit`, `assets`, `src`, `app_pages` dan dataset Excel ke repository yang memang dimaksudkan untuk deployment. Jangan unggah virtual environment, cache, atau rahasia. Periksa izin distribusi data Versus sebelum membuat repository publik. Proyek bersarang tidak diperlukan oleh aplikasi utama.
3. Buat aplikasi di Streamlit Community Cloud menggunakan repository/branch tersebut dengan entry point `app.py` pada root repository. Pilih versi Python yang didukung platform dan cocok dengan dependencies. Versi Python 3.12 atau 3.14 perlu dikonfirmasi sesuai environment deployment; runtime Cloud belum diuji.
4. Periksa log instalasi dan jalankan checklist browser pada URL hasil deployment. Tidak ada asumsi bahwa hasil localhost menjamin deployment berhasil.

## Keterbatasan analisis

Data merepresentasikan laptop di dataset, bukan pangsa penjualan atau harga pasar terkini. Korelasi tidak sama dengan kausalitas. K-Means memakai empat fitur spesifikasi; harga digunakan setelah clustering. GPU Proxy Score bukan benchmark. Ambang PassMark multi 5.000 merupakan aturan sementara proyek; skor yang tidak lengkap tidak dianggap nol. Relative Value Score adalah selisih Specification Score dan persentil harga (rentang teoritis −100 hingga +100), bukan persentase kualitas atau jaminan rekomendasi.

Phase 09 mempertahankan metode analisis. Pengujian visual menggunakan HTML dengan navbar/widget simulasi, bukan runtime Streamlit aktual. Validasi akhir di browser pengguna tetap diperlukan.

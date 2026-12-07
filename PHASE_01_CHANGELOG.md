# Phase 01 — Project Cleanup

- Routing enam halaman dipindahkan dari `app_pages/laptopscope.py` ke enam modul halaman.
- Isi fungsi render aktif dipertahankan; nama fungsi menjadi `render`.
- Helper bersama dipindahkan ke `src/components/dashboard.py`.
- CSS yang aktif sebelumnya dipindahkan ke `assets/styles.css`; `layout.py` menjadi pemuat tunggal.
- Nama halaman terakhir diselaraskan menjadi Key Insights & Recommendations.
- Sumber yang diganti dan modul monolitik asli disimpan dalam `_legacy/phase01_original_sources.zip`.
- Dataset, file analisis, preprocessing, requirements, dan proyek bersarang tidak diubah.
- `.venv` dan cache Python tingkat proyek utama dikeluarkan dari distribusi; `.git` dipertahankan.
- Modul lama lain tidak dihapus, agar materi analisis bisa diambil kembali pada fase redesign.
- Tidak ada perubahan formula scoring, K-Means, atau isi visual utama.

## Validasi
- Parsing/kompilasi sintaks Python source utama.
- Kesetaraan AST fungsi render aktif dengan fungsi asal (selain nama).
- Pemeriksaan integritas arsip dan kesetaraan CRC seluruh entri proyek bersarang serta data dan analisis.
- Streamlit tidak tersedia pada environment pemeriksaan; pengujian browser dan runtime belum dilakukan.
- Target satu layar tanpa scroll adalah pekerjaan fase design system dan redesign halaman, bukan hasil Phase 01.

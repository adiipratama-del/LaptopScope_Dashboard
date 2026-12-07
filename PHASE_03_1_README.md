# Phase 03.1 — Rendering & Branding Fix

Patch untuk proyek yang sudah memakai Phase 02 dan Phase 03. Hentikan Streamlit, ekstrak patch ke direktori sementara, gabungkan isinya ke root project, lalu pilih Replace untuk lima file yang diperbarui. Jangan hapus folder lain. Tidak perlu pip install atau membuat venv baru.

- Grafik Overview dan ikon diubah dari inline SVG ke image data URI, dengan namespace dan warna/font eksplisit. Data dan rumus tidak diubah.
- Logo resmi yang diunggah dipotong dan latar netralnya dibuat transparan secara programatik. Logo dan favicon disimpan lokal dalam PNG.
- Tinggi grid Overview dikurangi 26–32 px untuk memberi ruang wrapper Streamlit; scrolling tetap diizinkan jika viewport terlalu kecil.
- Navbar native dan rute dipertahankan.

Validasi: sintaks tiga file Python, pembacaan 1.249 baris dataset asli, parsing seluruh SVG image dan rasterisasi kedua grafik berhasil. Browser Chromium tidak tersedia pada sesi ini, sehingga pengujian runtime Streamlit, sanitizer, favicon, dan tanpa scrolling masih perlu dilakukan pada browser pengguna.

Jalankan ` .\.venv\Scripts\python.exe -m streamlit run app.py ` dari root proyek. Refresh Chrome dengan Ctrl+F5. Periksa dua grafik, ikon KPI, logo, favicon, CTA, dropdown dan scrollbar. Jika ada masalah, kirim screenshot.

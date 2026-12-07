# Phase 08 — Key Insights & Recommendations
Gabungkan isi ZIP ke root proyek Phase 07. Ganti app_pages/analytical_journey/key_insights.py; tambahkan assets/insights.css. Tidak ada dependency baru. Jalankan .\.venv\Scripts\python.exe -m streamlit run app.py dan buka Insights.

Enam panel: pasar, korelasi, segmen, top 3 nilai relatif, rekomendasi, kesimpulan. Semua statistik dihitung dari dataset dan fungsi analisis yang sudah ada. Ranking bukan rekomendasi pembelian absolut. Harga tidak diverifikasi sebagai harga terkini. GPU Proxy bukan benchmark. Ambang PassMark 5000 tetap sementara.

Validasi: Python compile, generasi HTML dengan dataset asli, perhitungan clustering dan scoring berhasil. Streamlit runtime belum diuji; Chromium screenshot timeout. Target compact desktop belum terverifikasi. Tidak ada perubahan pada halaman lain, dataset, formula, routing, nested project atau environment.

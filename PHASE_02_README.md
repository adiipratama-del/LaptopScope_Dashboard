# LAPTOPSCOPE — Phase 02: Global Design System

Patch untuk Phase 01. Ekstrak ke folder sementara, lalu salin isi patch ke root proyek (folder yang berisi app.py). Izinkan overwrite lima file yang sudah ada. Jangan mengganti keseluruhan folder src atau assets. Simpan backup lima file lokal jika ada perubahan sendiri.

File yang diganti:
- app.py — meneruskan halaman aktif ke navbar, tidak mengubah routing.
- .streamlit/config.toml — tema dan toolbar minimal.
- assets/styles.css — mengganti CSS lama secara penuh, bukan menambah patch CSS.
- src/components/layout.py — logo SVG laptop, native dropdown, active state, pemuat CSS.
- src/components/dashboard.py — palet visual dan tema chart; data/scoring/model tidak diubah.

Jalankan ulang dari terminal PowerShell proyek (environment yang telah berfungsi):
```
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Hentikan proses lama dengan Ctrl+C sebelum menjalankan kembali karena config berubah. Buka Chrome/Edge pada localhost:8501 atau Network URL.

Uji: Overview, kedua menu Analysis, kedua menu Explore, Insights; dropdown dalam fullscreen/split screen; active state; refresh URL halaman langsung; cek chart dan filter. Uji zoom 100% pada resolusi 1366x768, 1600x900 dan 1920x1080 jika tersedia.

Batas fase: desain konten enam halaman masih lama. Single-screen layout belum dijamin, tidak ada CSS yang menyembunyikan overflow vertikal halaman. KPI berikon, hero split dengan laptop, panel chart grid, dan komposisi halaman dikerjakan pada fase berikutnya. Font Google membutuhkan koneksi; fallback Georgia/Arial tersedia. Header/toolbar native disembunyikan untuk desain bersih; akses pengaturan Streamlit melalui toolbar tidak tersedia pada tampilan ini.

Validasi lokal penyusun: sintaks Python, parsing TOML dan CSS; browser/runtime Streamlit belum diuji karena Streamlit tidak tersedia di environment penyusun. Tidak ada perubahan pada dataset, nested project, environment, Git, metode analisis, atau file halaman.

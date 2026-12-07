# Phase 04 — Preprocessing & EDA

## Pemasangan (setelah Phase 03.1)
1. Hentikan Streamlit dengan Ctrl+C.
2. Ekstrak patch. Gabungkan isinya ke folder utama yang memuat app.py.
3. Ganti app_pages/analytical_journey/eda.py; tambahkan assets/eda.css.
4. Jalankan `.\.venv\Scripts\python.exe -m streamlit run app.py`.
5. Buka Analysis → Preprocessing & EDA. Refresh browser jika perlu.

Tidak ada perubahan pada app.py, styles.css, halaman Overview, dataset, metode preprocessing, scoring, clustering, environment, Git, atau nested project. Tidak ada dependency baru.

## Isi dan metode
- Header dan 4 KPI dinamis; alur preprocessing 4 tahap dengan detail kualitas data semua variabel (105 pada dataset saat ini).
- Histogram persen dengan interval tetap Rp10 juta, garis median; persentase Rp15–<30 juta dihitung langsung dari data, bukan dari bin histogram.
- Top 10 brand menurut jumlah laptop. Lima brand dengan jumlah terbanyak menjadi grafik median harga; detail menampilkan 10 brand.
- Matriks Pearson 8 variabel (harga, CPU single/multi, turbo GPU MHz, RAM, storage, berat, layar). GPU MHz bukan GPU benchmark. Nilai ekstrem tidak dikeluarkan; missing ditangani pairwise.
- Lima sampel random state 42, nama dan harga lengkap pada detail.
- Key Insight dihitung berdasarkan korelasi absolut terbesar dengan harga di antara fitur yang diuji. Korelasi bukan kausalitas.
- EDA memakai harga positif dan brand tersedia. Preprocessing tetap hanya normalisasi placeholder; pemeriksaan duplikasi dan kolom konstan tidak menghapus data. Modul eda_sections lama tidak diaktifkan kembali.

## Implementasi dan pengujian
Grafik statis dinamis berupa SVG data URI (bukan inline SVG), heatmap dan tabel HTML, detail melalui HTML details/summary. CSS khusus halaman dipisah dari CSS global; tidak menggunakan overflow:hidden untuk menyembunyikan scrollbar halaman. Grafik ringkas tidak memiliki hover/zoom Plotly; angka detail tersedia di tabel. Semua detail merupakan panel yang boleh discroll saat dibuka.

Sintaks Python diuji; HTML dengan data asli dirender melalui Chromium dengan navbar tiruan. Semua gambar tampil; 4 panel detail berhasil dibuka/ditutup. Preview desktop 1366×650, 1366×768, 1600×900, 1920×1080 tidak memiliki overflow halaman atau panel tertutup. Mobile boleh scroll. Streamlit belum tersedia pada environment pemeriksaan, sehingga sanitizer aktual, navigasi ke Modeling, dan tinggi wrapper asli perlu diuji lokal.

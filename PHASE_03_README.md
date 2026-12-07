# LAPTOPSCOPE — Phase 03: Overview Redesign

## Pemasangan
Patch ini dipasang di atas Phase 01 dan Phase 02. Stop Streamlit (Ctrl+C), ekstrak ZIP, lalu gabungkan isinya ke folder utama yang berisi app.py. Replace app_pages/analytical_journey/project_overview.py jika diminta. Jangan mengganti folder proyek secara keseluruhan. File assets/overview.css dan assets/images/overview-laptop.svg merupakan aset baru khusus Overview. Tidak ada library baru.

Jalankan:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Perubahan
- Split hero, CTA Mulai Eksplorasi (Preprocessing & EDA), dan detail Tentang Proyek.
- Ilustrasi laptop SVG lokal, bukan foto produk; grafik di layar ilustrasi bukan hasil analisis.
- Empat KPI dan floating cards berasal dari dataset yang dimuat oleh loader asli.
- Distribusi harga: histogram persen, interval Rp10 juta, garis median putus-putus; hover browser menampilkan jumlah dan persentase.
- Peta brand: top 5 menurut jumlah baris pada dataset, bukan pangsa pasar penjualan aktual.
- Key Insight: proporsi harga valid di bawah Rp40 juta; menggunakan nilai dinamis.
- CSS khusus Overview tidak mengubah halaman lainnya. Layout berbasis viewport pada desktop; layar kecil boleh scroll agar informasi tidak terpotong. Tidak menggunakan teknik menyembunyikan scrollbar.
- Grafik ringkasan berupa SVG dinamis dari dataset; grafik analitik Plotly pada halaman lainnya tetap dipertahankan.

## Angka validasi untuk dataset sekarang
1.249 laptop, 105 variabel, 31 brand; median harga Rp28,55 juta; 71,1% harga valid di bawah Rp40 juta; 43,4% harga valid berada pada Rp15 juta sampai kurang dari Rp30 juta. Top 5: Lenovo 319, ASUS 242, MSI 142, Dell 131, HP 81. Semua angka dashboard dihitung ulang ketika data berubah (mengikuti mekanisme cache loader proyek).

## Pengujian
- Sintaks Python dan integritas ZIP diperiksa.
- HTML Overview dihasilkan dari Excel asli dan diuji di Chromium menggunakan shell/navbar tiruan pada viewport 1366×650, 1600×900, 1920×1080; tinggi dokumen cocok dengan viewport dalam tes tersebut. Pada lebar 390 piksel, halaman menggunakan scroll vertikal tanpa overflow horizontal. Detail Tentang Proyek dapat dibuka pada preview HTML.
- Runtime Streamlit, sanitasi HTML pada versi Streamlit lokal, dan perpindahan halaman melalui CTA belum dapat diuji di environment ini. Periksa dengan browser Chrome/Edge pada zoom 100% setelah memasang patch.
- Jika navbar Phase 02, CTA atau tampilan satu layar masih bermasalah, kirim screenshot fullscreen (browser biasa, bukan browser internal VS Code). Tidak perlu menambah patch CSS sembarangan.

Dataset, model, scoring, requirements, app.py, navbar global, .venv, Git, dan proyek bersarang tidak diubah oleh patch.

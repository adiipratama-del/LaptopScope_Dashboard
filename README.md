# Laptop Analytics Dashboard

Starter project untuk dashboard analisis harga dan spesifikasi laptop.

## 1. Prasyarat

- Windows 10/11
- Python 3.11 (disarankan agar versi lokal dan deployment seragam)
- VS Code
- Git

Pastikan Python dapat dipanggil dari PowerShell:

```powershell
python --version
```

## 2. Buka project

1. Ekstrak ZIP ini.
2. Buka VS Code.
3. Pilih **File > Open Folder**.
4. Pilih folder `Laptop-Analytics-Dashboard-Starter`.
5. Buka terminal VS Code melalui **Terminal > New Terminal**.

## 3. Buat virtual environment

Jalankan satu per satu di terminal PowerShell:

```powershell
python -m venv .venv
```

Aktifkan:

```powershell
.venv\Scripts\Activate.ps1
```

Jika PowerShell memblokir aktivasi script, jalankan perintah berikut hanya untuk terminal yang sedang dibuka:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Kemudian ulangi:

```powershell
.venv\Scripts\Activate.ps1
```

Jika berhasil, biasanya terminal menampilkan `(.venv)` di awal baris.

## 4. Install library

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Jalankan dashboard

```powershell
streamlit run app.py
```

Browser akan terbuka ke alamat lokal Streamlit (biasanya `http://localhost:8501`).

Untuk menghentikan aplikasi, kembali ke terminal dan tekan `Ctrl + C`.

## 6. Letakkan dataset

Simpan dataset CSV final di:

`data/processed/laptops.csv`

Kolom nama/format dataset belum diasumsikan final. Fungsi loader sudah disiapkan untuk membaca file tersebut, tetapi analisis setiap fitur harus menunggu data dictionary dan nama kolom final.

Jangan memasukkan data sensitif atau file besar ke GitHub tanpa kesepakatan tim. Putuskan bersama apakah dataset akan disimpan di repository atau disediakan melalui penyimpanan eksternal untuk deployment.

## 7. Struktur kerja GitHub yang disarankan

- `main`: versi stabil yang sudah diperiksa.
- Setiap anggota bekerja pada branch fitur masing-masing.
- Jangan mengerjakan langsung di `main`.
- Ambil perubahan terbaru sebelum mulai bekerja.
- Commit dengan pesan yang menjelaskan perubahan.
- Push branch ke GitHub dan ajukan Pull Request.
- Minta minimal satu anggota melakukan review sebelum merge.

Contoh:

```powershell
git switch main
git pull origin main
git switch -c feature/eda-market-overview
```

Setelah mengubah file:

```powershell
git add .
git commit -m "Add market overview charts"
git push -u origin feature/eda-market-overview
```

## 8. Catatan penting

- `app.py` adalah entrypoint dan pengatur navigasi.
- Halaman dan fitur dipisah dalam folder `app_pages/`.
- Fungsi bersama ditempatkan di `src/`.
- Dataset dibaca melalui `src/data/loader.py`, bukan dibaca ulang dengan cara berbeda di setiap halaman.
- File halaman saat ini merupakan kerangka awal, bukan analisis final.
- Jangan mengganti nama kolom dataset berdasarkan perkiraan. Gunakan data dictionary yang sudah disepakati.

## Referensi resmi

- VS Code: https://code.visualstudio.com/docs
- Python: https://docs.python.org/3/
- Streamlit: https://docs.streamlit.io/
- Streamlit multipage apps: https://docs.streamlit.io/develop/concepts/multipage-apps/overview
- GitHub: https://docs.github.com/en/get-started
- Streamlit Community Cloud: https://docs.streamlit.io/deploy/streamlit-community-cloud

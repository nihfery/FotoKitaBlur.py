
## Fitur

- Deteksi gesture peace/V sign secara real-time.
- Blur otomatis saat gesture terdeteksi.
- Kembali normal saat gesture tidak terdeteksi.
- Mendukung pilihan index kamera.
- Bisa mengatur tingkat blur.
- Bisa menyembunyikan landmark tangan.

## Requirement

- Windows
- Python 3.9 sampai 3.12
- Webcam

> Catatan: project ini disarankan memakai Python 3.12. MediaPipe versi yang dipakai belum cocok untuk Python 3.13 atau 3.14.

## Instalasi

Clone repository atau buka folder project ini, lalu jalankan PowerShell di folder project.

Jika kamu punya Python 3.12:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Kalau command `py -3.12` tidak tersedia, install Python 3.12 dari:

https://www.python.org/downloads/

Saat install, centang **Add python.exe to PATH**.

## Menjalankan Aplikasi

Pastikan virtual environment aktif, lalu jalankan:

```powershell
python main.py
```

Tunjukkan gesture jari peace/V sign ke kamera. Preview akan menjadi blur saat gesture terdeteksi.

Tekan `Q` atau `ESC` untuk keluar.

## Opsi Command

Menggunakan kamera lain:

```powershell
python main.py --camera 1
```

Mengatur tingkat blur:

```powershell
python main.py --blur 99
```

Menyembunyikan landmark tangan:

```powershell
python main.py --no-landmarks
```

Menggabungkan beberapa opsi:

```powershell
python main.py --camera 1 --blur 99 --no-landmarks
```

## Troubleshooting

Jika muncul error Python 3.13 atau 3.14:

```text
Project ini membutuhkan Python 3.9 sampai 3.12
```

Gunakan Python 3.12 untuk membuat virtual environment:

```powershell
py -3.12 -m venv .venv
```

Jika kamera tidak terbuka:

- Coba jalankan dengan `--camera 1`.
- Pastikan kamera tidak sedang dipakai aplikasi lain.
- Cek izin kamera di Windows Settings.

Jika deteksi gesture kurang akurat:

- Pastikan ruangan cukup terang.
- Hadapkan telapak tangan ke kamera.
- Jaga tangan tetap terlihat penuh di frame.
- Coba ubah posisi tangan sedikit lebih jauh dari kamera.

Jika PowerShell menolak aktivasi virtual environment:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Struktur Project

```text
.
|-- main.py
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Dependency

Dependency utama ada di `requirements.txt`:

```text
mediapipe==0.10.21
numpy<2
protobuf>=4.25.3,<5
opencv-contrib-python<4.12
```

Versi ini dipilih supaya API `mp.solutions` dari MediaPipe tetap tersedia dan kompatibel dengan kode project.

## Privasi

Aplikasi ini memproses frame webcam secara lokal di komputer. Project ini tidak mengirim, menyimpan, atau mengunggah gambar/video kamera.


by nihfery_
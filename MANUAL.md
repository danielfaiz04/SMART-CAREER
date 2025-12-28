# Smart Career Manual Book

## Pendahuluan

Selamat datang di **Smart Career**, platform pencarian kerja cerdas yang menggunakan kecerdasan buatan (AI) untuk mencocokkan pencari kerja dengan lowongan pekerjaan yang tepat. Manual ini akan memandu Anda melalui instalasi, penggunaan, dan pengembangan aplikasi ini.

## Fitur Utama

- **Pencarian Berbasis AI**: Gunakan bahasa natural untuk mencari pekerjaan.
- **Matching Pintar**: Sistem menggunakan TF-IDF dan cosine similarity untuk menemukan kecocokan terbaik.
- **Posting Lowongan**: Employer dapat memposting lowongan kerja dengan mudah.
- **Kontak Langsung**: Hubungi employer langsung melalui email atau WhatsApp.

## Persyaratan Sistem

- Python 3.8 atau lebih tinggi
- Database SQLite (terintegrasi)
- Dependencies: Flask, SQLAlchemy, scikit-learn, pandas, numpy

## Instalasi

1. **Clone atau Download Repository**:
   ```
   git clone <repository-url>
   cd "SMART CAREER"
   ```

2. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

3. **Inisialisasi Database**:
   Jalankan aplikasi untuk pertama kali, database akan dibuat otomatis.

4. **Jalankan Aplikasi**:
   ```
   python app.py
   ```
   Aplikasi akan berjalan di `http://localhost:5000`

## Struktur Proyek

```
SMART CAREER/
├── app.py              # Aplikasi utama Flask
├── models.py           # Model database (Job)
├── ai_engine.py        # Engine AI untuk matching
├── requirements.txt    # Dependencies Python
├── static/             # File statis (CSS, JS)
│   ├── css/
│   └── js/
├── templates/          # Template HTML
│   ├── base.html
│   ├── index.html
│   ├── results.html
│   ├── job_detail.html
│   └── employer.html
└── instance/           # Database SQLite
```

## Penggunaan

### Untuk Pencari Kerja

1. **Halaman Utama**: Kunjungi `http://localhost:5000`
2. **Pencarian**: Masukkan deskripsi skill, passion, atau role impian dalam bahasa natural.
   - Contoh: "Saya suka Python dan membangun aplikasi web backend"
3. **Hasil**: Lihat daftar pekerjaan yang cocok dengan skor kecocokan.
4. **Detail Pekerjaan**: Klik pada pekerjaan untuk melihat detail lengkap.
5. **Kontak**: Hubungi employer melalui email atau WhatsApp.

### Untuk Employer

1. **Posting Lowongan**: Kunjungi `http://localhost:5000/employer`
2. **Isi Form**:
   - Job Title
   - Company Name
   - Location
   - Job Description
   - Required Skills (pisahkan dengan koma)
   - Contact Email
   - Contact Phone (WhatsApp)
3. **Submit**: Lowongan akan tersimpan dan dapat dicari oleh pencari kerja.

## Cara Kerja AI Engine

Sistem menggunakan algoritma berikut:

1. **Preprocessing**: Gabungkan title, skills, description, dan location menjadi satu string konten.
2. **Vectorization**: Gunakan TF-IDF untuk mengubah teks menjadi vektor numerik.
3. **Similarity Calculation**: Hitung cosine similarity antara query pengguna dan setiap lowongan.
4. **Ranking**: Urutkan hasil berdasarkan skor similarity (dalam persen).
5. **Filtering**: Hanya tampilkan hasil dengan skor > 5%.

## Pengembangan

### Menambah Fitur

- **Model Database**: Edit `models.py` untuk menambah field baru pada Job.
- **Route Baru**: Tambahkan route di `app.py`.
- **Template**: Buat template HTML baru di folder `templates/`.
- **AI Logic**: Modifikasi `ai_engine.py` untuk algoritma matching yang lebih canggih.

### Testing

- Jalankan aplikasi dan test semua route.
- Pastikan database terinisialisasi dengan benar.
- Test pencarian dengan berbagai query.

### Deployment

Untuk production:
- Gunakan database yang lebih robust seperti PostgreSQL.
- Konfigurasi environment variables untuk SECRET_KEY.
- Deploy ke server seperti Heroku, AWS, atau VPS.

## Troubleshooting

- **Error Database**: Pastikan folder `instance/` ada dan writable.
- **Dependencies**: Jalankan `pip install -r requirements.txt` jika ada error import.
- **Port Conflict**: Jika port 5000 digunakan, ubah di `app.py` dengan `app.run(port=XXXX)`.

## Kontribusi

Untuk berkontribusi:
1. Fork repository.
2. Buat branch fitur baru.
3. Commit perubahan.
4. Push dan buat Pull Request.

## Lisensi

Aplikasi ini menggunakan lisensi MIT. Lihat file LICENSE untuk detail.

## Kontak

Jika ada pertanyaan, hubungi developer di [email-developer].

---

*Manual ini dibuat untuk versi aplikasi saat ini. Update manual jika ada perubahan signifikan.*
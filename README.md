# 🚗 Sistem Rekomendasi Mobil (DSS - Decision Support System)

Sebuah aplikasi berbasis web yang berfungsi sebagai asisten virtual untuk membantu calon pembeli memilih mobil yang sesuai dengan kebutuhan teknis dan batasan budget. Aplikasi ini mengklasifikasikan berbagai model mobil populer di pasar Indonesia berdasarkan segmentasi pasar dan fitur spesifik.

---

## ✨ Fitur Utama
* **Smart Filtering:** Filter berlapis mulai dari Budget, Kapasitas Penumpang, hingga Sistem Penggerak (FWD/RWD/AWD).
* **Feature Toggle System:** Pengguna dapat menentukan fitur wajib seperti Mesin Turbo, Teknologi Hybrid, Sunroof, hingga sistem keselamatan ADAS (TSS/Sensing).
* **Technical Insights:** Memberikan informasi mengenai *Ground Clearance* (GC) untuk memastikan mobil sesuai dengan medan jalan yang akan dilalui.
* **Database Interaktif:** Pengguna dapat melihat seluruh daftar database mobil dalam format tabel yang dapat diurutkan.

---

## 🛠️ Tech Stack
* **Framework:** [Streamlit](https://streamlit.io/)
* **Data Handling:** [Pandas](https://pandas.pydata.org/)
* **Language:** Python 3.x
* **Deployment:** Support for Streamlit Cloud

---

## 📂 Struktur Data
Aplikasi ini mengelola data mobil dalam format *List of Dictionaries* yang mencakup variabel:
* **Kelas:** LCGC, LMPV, LSUV, MSUV, Hatchback, dll.
* **Harga:** Batas bawah harga (Juta Rupiah).
* **Mekanikal:** Tipe penggerak roda dan keberadaan Mesin Turbo/Hybrid.
* **Luxury & Safety:** Ketersediaan Sunroof, Kamera 360, Audio Premium, dan ADAS.

---

## 🚀 Cara Menjalankan

1.  **Clone Repositori:**
    ```bash
    git clone [https://github.com/RayanHakim/Car-Recommendation-System.git](https://github.com/RayanHakim/Car-Recommendation-System.git)
    cd Car-Recommendation-System
    ```

2.  **Instalasi Dependensi:**
    ```bash
    pip install streamlit pandas
    ```

3.  **Jalankan Aplikasi:**
    ```bash
    streamlit run app.py
    ```

---

## 👨‍💻 Developer
**Rayan Hakim**
*Automotive Data Analyst & Software Developer*

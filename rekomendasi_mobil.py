import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sistem Rekomendasi Mobil Jepang", page_icon="🚗")
st.title("🚗 Sistem Rekomendasi Mobil Jepang")
st.markdown("---")

# DATABASE MOBIL LENGKAP DENGAN TAG SPESIFIK
cars = [
    {"nama": "Toyota Agya GR Sport", "kelas": "LCGC", "brand": "Toyota", "harga_min": 167, "seat": 5, "penggerak": "FWD", "fitur": "DNGA, LED, Irit", "gc": "Rendah", "audio": "Standar", "safety": False, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Honda Brio Satya", "kelas": "LCGC", "brand": "Honda", "harga_min": 165, "seat": 5, "penggerak": "FWD", "fitur": "i-VTEC, Lincah", "gc": "Rendah", "audio": "Standar", "safety": False, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Toyota Avanza", "kelas": "LMPV", "brand": "Toyota", "harga_min": 237, "seat": 7, "penggerak": "FWD", "fitur": "TSS, Long Sofa", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Mitsubishi Xpander", "kelas": "LMPV", "brand": "Mitsubishi", "harga_min": 261, "seat": 7, "penggerak": "FWD", "fitur": "Cruise, Suspensi", "gc": "Tinggi", "audio": "Standar", "safety": False, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Suzuki Ertiga Hybrid", "kelas": "LMPV", "brand": "Suzuki", "harga_min": 230, "seat": 7, "penggerak": "FWD", "fitur": "ISG, Senyap", "gc": "Sedang", "audio": "Standar", "safety": False, "turbo": False, "hybrid": True, "sunroof": False, "cam360": False},
    {"nama": "Hyundai Stargazer", "kelas": "LMPV", "brand": "Hyundai", "harga_min": 249, "seat": 7, "penggerak": "FWD", "fitur": "Bluelink, ADAS", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Toyota Rush GR Sport", "kelas": "LSUV", "brand": "Toyota", "harga_min": 282, "seat": 7, "penggerak": "RWD", "fitur": "Tangguh, 6 Airbags", "gc": "Tinggi", "audio": "Standar", "safety": False, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Honda BR-V N7X", "kelas": "LSUV", "brand": "Honda", "harga_min": 292, "seat": 7, "penggerak": "FWD", "fitur": "Sensing, Remote Start", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Mitsubishi Xpander Cross", "kelas": "LSUV", "brand": "Mitsubishi", "harga_min": 319, "seat": 7, "penggerak": "FWD", "fitur": "AYC, Gagah", "gc": "Sangat Tinggi", "audio": "Standar", "safety": False, "turbo": False, "hybrid": False, "sunroof": False, "cam360": True},
    {"nama": "Toyota Raize", "kelas": "LSUV", "brand": "Toyota", "harga_min": 235, "seat": 5, "penggerak": "FWD", "fitur": "Turbo, TSS", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": True, "hybrid": False, "sunroof": False, "cam360": False},
    {"nama": "Honda HR-V", "kelas": "LSUV", "brand": "Honda", "harga_min": 375, "seat": 5, "penggerak": "FWD", "fitur": "Panoramic, Sensing", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": False, "hybrid": False, "sunroof": True, "cam360": False},
    {"nama": "Toyota Innova Zenix", "kelas": "MMPV", "brand": "Toyota", "harga_min": 425, "seat": 7, "penggerak": "FWD", "fitur": "Hybrid, Ottoman", "gc": "Tinggi", "audio": "Premium", "safety": True, "turbo": False, "hybrid": True, "sunroof": True, "cam360": True},
    {"nama": "Mitsubishi Pajero Sport", "kelas": "MSUV", "brand": "Mitsubishi", "harga_min": 560, "seat": 7, "penggerak": "4WD", "fitur": "Sunroof, Offroad", "gc": "Sangat Tinggi", "audio": "Standar", "safety": True, "turbo": True, "hybrid": False, "sunroof": True, "cam360": True},
    {"nama": "Toyota Fortuner GR", "kelas": "MSUV", "brand": "Toyota", "harga_min": 570, "seat": 7, "penggerak": "4WD", "fitur": "Power Back Door, GR", "gc": "Sangat Tinggi", "audio": "Standar", "safety": True, "turbo": True, "hybrid": False, "sunroof": False, "cam360": True},
    {"nama": "Mazda CX-5", "kelas": "MSUV", "brand": "Mazda", "harga_min": 618, "seat": 5, "penggerak": "AWD", "fitur": "Bose Audio, i-Activsense", "gc": "Tinggi", "audio": "Premium", "safety": True, "turbo": False, "hybrid": False, "sunroof": True, "cam360": True},
    {"nama": "Honda CR-V Turbo", "kelas": "MSUV", "brand": "Honda", "harga_min": 740, "seat": 7, "penggerak": "FWD", "fitur": "Panoramic, Connect", "gc": "Tinggi", "audio": "Standar", "safety": True, "turbo": True, "hybrid": False, "sunroof": True, "cam360": True},
    {"nama": "Honda City Hatchback", "kelas": "Hatchback", "brand": "Honda", "harga_min": 352, "seat": 5, "penggerak": "FWD", "fitur": "Ultra Seat, Sensing", "gc": "Rendah", "audio": "Standar", "safety": True, "turbo": False, "hybrid": False, "sunroof": False, "cam360": False}
]

menu = st.sidebar.selectbox("Pilih Menu", ["Cari Rekomendasi", "Lihat Semua Mobil"])

if menu == "Cari Rekomendasi":
    st.subheader("📋 Kuesioner Filter Akurat")
    
    col1, col2 = st.columns(2)
    with col1:
        budget = st.number_input("Budget Maksimal (Juta):", 150, 900, 400)
    with col2:
        seat_pref = st.selectbox("Kapasitas Kursi:", [5, 7])

    st.write("---")
    
    # FILTER SISTEM PENGGERAK (Mutually Exclusive)
    drive_pref = st.radio("Pilih Sistem Penggerak:", 
                         ["Bebas", "FWD (Roda Depan - Irit & Efisien)", "RWD/4WD/AWD (Roda Belakang/Semua - Tangguh Tanjakan)"])

    st.write("**Filter Fitur Wajib (Hanya muncul jika cocok):**")
    
    c1, c2 = st.columns(2)
    with c1:
        f_safety = st.toggle("Fitur Safety ADAS (TSS/Sensing)")
        f_turbo = st.toggle("Mesin Turbo")
        f_hybrid = st.toggle("Teknologi Hybrid")
    with c2:
        f_sunroof = st.toggle("Sunroof / Panoramic")
        f_cam360 = st.toggle("Kamera 360 / Parkir Canggih")
        f_audio = st.toggle("Audio Premium (Bose/JBL/dkk)")

    f_height = st.toggle("Cari Mobil Tinggi (Ground Clearance Tinggi)")

    if st.button("Cari Mobil"):
        # STEP 1: Filter Budget & Seat
        results = [c for c in cars if c["harga_min"] <= budget and c["seat"] == seat_pref]

        # STEP 2: Filter Penggerak
        if "FWD" in drive_pref:
            results = [c for c in results if c["penggerak"] == "FWD"]
        elif "RWD" in drive_pref:
            results = [c for c in results if c["penggerak"] in ["RWD", "4WD", "AWD", "AWD"]]

        # STEP 3: Hard Filtering Fitur
        if f_safety: results = [c for c in results if c["safety"]]
        if f_turbo: results = [c for c in results if c["turbo"]]
        if f_hybrid: results = [c for c in results if c["hybrid"]]
        if f_sunroof: results = [c for c in results if c["sunroof"]]
        if f_cam360: results = [c for c in results if c["cam360"]]
        if f_audio: results = [c for c in results if c["audio"] == "Premium"]
        if f_height: results = [c for c in results if c["gc"] in ["Tinggi", "Sangat Tinggi"]]

        # STEP 4: Sort
        results = sorted(results, key=lambda x: x["harga_min"])

        st.markdown(f"### 🎯 Menemukan {len(results)} Mobil Sesuai:")
        
        if results:
            for car in results:
                with st.expander(f"💰 Rp {car['harga_min']}jt | {car['nama']}"):
                    st.write(f"**Penggerak:** {car['penggerak']} | **Brand:** {car['brand']}")
                    st.write(f"**Fitur:** {car['fitur']}")
                    st.write(f"**Ground Clearance:** {car['gc']}")
        else:
            st.warning("Tidak ada mobil yang memenuhi SEMUA kriteria. Coba kurangi filter.")

else:
    st.subheader("📂 Database Mobil")
    st.dataframe(pd.DataFrame(cars), use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.write("Aplikasi Rekomendasi Mobil")
import datetime

# --- Data Inventaris Obat ---
# Nama Obat: [Jenis, Penjelasan Singkat, Dosis Umum, Stok Awal]
INVENTARIS_OBAT = {
    "Paracetamol 500mg": ["Analgesik/Antipiretik", "Meredakan nyeri dan menurunkan demam.", "1-2 tablet, 3-4 kali sehari.", 50],
    "Ibuprofen 400mg": ["NSAID/Analgesik", "Meredakan nyeri, peradangan, dan demam.", "1 tablet, 3 kali sehari sesudah makan.", 45],
    "Amoxicillin 500mg": ["Antibiotik", "Mengobati infeksi bakteri.", "1 tablet, 3 kali sehari selama 5-7 hari (harus dengan resep).", 30],
    "Vitamin C 1000mg": ["Suplemen", "Meningkatkan daya tahan tubuh.", "1 tablet sehari.", 60],
    "Omeprazole 20mg": ["Penghambat Pompa Proton", "Mengobati tukak lambung dan GERD.", "1 kapsul sebelum makan, 1-2 kali sehari.", 40],
    "Loratadine 10mg": ["Antihistamin", "Meredakan gejala alergi (bersin, gatal, ruam).", "1 tablet sehari.", 55],
    "Cetirizine 10mg": ["Antihistamin", "Meredakan gejala alergi.", "1 tablet sehari.", 50],
    "Dextromethorphan": ["Antitusif", "Meredakan batuk kering.", "5-10 ml sirup, 3 kali sehari.", 70],
    "Guaifenesin": ["Ekspektoran", "Membantu mengencerkan dahak.", "200-400 mg, 4 kali sehari.", 65],
    "Oralit": ["Rehidrasi", "Mengganti cairan dan elektrolit akibat diare.", "1 sachet dilarutkan dalam 200 ml air, setiap selesai BAB.", 80],
    "Diapet (Attapulgite)": ["Antidiare", "Mengurangi frekuensi buang air besar.", "2 tablet setiap selesai BAB, maksimal 12 tablet per hari.", 45],
    "Betadine Solution": ["Antiseptik", "Membunuh kuman pada luka.", "Oleskan secukupnya pada luka.", 90],
    "Minyak Kayu Putih": ["Obat Gosok", "Meredakan perut kembung dan gatal akibat gigitan serangga.", "Oleskan pada bagian yang sakit.", 75],
    "Balsem Otot": ["Analgesik Topikal", "Meredakan nyeri otot dan pegal-pegal.", "Oleskan dan pijat pada area yang sakit.", 50],
    "Hydrocortisone Cream": ["Kortikosteroid Topikal", "Meredakan peradangan dan gatal pada kulit.", "Oleskan tipis 2-3 kali sehari.", 35],
    "Salbutamol Inhaler": ["Bronkodilator", "Membuka saluran pernapasan pada asma.", "Sesuai anjuran dokter.", 20],
    "Metformin 500mg": ["Antidiabetes", "Menurunkan kadar gula darah pada pasien diabetes tipe 2.", "Sesuai anjuran dokter.", 30],
    "Amlodipine 5mg": ["Antihipertensi", "Menurunkan tekanan darah tinggi.", "Sesuai anjuran dokter.", 25],
    "Folic Acid": ["Suplemen", "Mencegah anemia dan penting untuk perkembangan janin.", "1 tablet sehari.", 60],
    "Zinc Sulfate Sirup": ["Suplemen", "Pelengkap pengobatan diare pada anak.", "Sesuai anjuran dokter/usia anak.", 40],
    "Dulcolax (Bisacodyl)": ["Laksatif", "Mengatasi sembelit.", "1-2 tablet sebelum tidur.", 35],
    "Entrostop (Kombinasi)": ["Antidiare", "Menghentikan diare.", "Sesuai dosis pada kemasan.", 40]
}

# --- Log Transaksi (Kosong di awal) ---
LOG_TRANSAKSI = []

# --- Fungsi-Fungsi Inventaris ---

def tampilkan_inventaris():
    """Menampilkan daftar lengkap inventaris obat."""
    print("\n--- 💊 Daftar Inventaris Obat Sehat ---")
    print(f"| {'No.':<4} | {'Nama Obat':<25} | {'Jenis':<20} | {'Stok':<5} | {'Dosis Umum':<30} |")
    print("-" * 100)
    
    nomor = 1
    for nama, data in INVENTARIS_OBAT.items():
        jenis, _, dosis, stok = data
        print(f"| {nomor:<4} | {nama:<25} | {jenis:<20} | {stok:<5} | {dosis[:30]:<30} |")
        nomor += 1
    print("-" * 100)

def cari_obat(nama_obat):
    """Mencari dan menampilkan detail spesifik obat."""
    nama_obat = nama_obat.strip()
    # Mencari yang mirip (case-insensitive)
    for nama, data in INVENTARIS_OBAT.items():
        if nama_obat.lower() in nama.lower():
            jenis, penjelasan, dosis, stok = data
            print(f"\n--- 🔍 Detail Obat: {nama} ---")
            print(f"  Jenis: {jenis}")
            print(f"  Penjelasan: {penjelasan}")
            print(f"  Dosis Umum: {dosis}")
            print(f"  Stok Tersedia: {stok}")
            return
    print(f"\n❌ Obat '{nama_obat}' tidak ditemukan dalam inventaris.")

def lakukan_transaksi():
    """Memproses transaksi (penjualan/pengeluaran obat)."""
    tampilkan_inventaris()
    
    nama_transaksi = input("Masukkan Nama Obat yang akan dikeluarkan: ").strip()
    
    # Cari nama obat yang paling mendekati
    obat_ditemukan = None
    for nama in INVENTARIS_OBAT.keys():
        if nama_transaksi.lower() in nama.lower():
            obat_ditemukan = nama
            break
            
    if not obat_ditemukan:
        print(f"❌ Obat '{nama_transaksi}' tidak ditemukan.")
        return

    try:
        jumlah = int(input(f"Masukkan Jumlah {obat_ditemukan} yang akan dikeluarkan: "))
    except ValueError:
        print("❌ Jumlah harus berupa angka.")
        return

    if jumlah <= 0:
        print("❌ Jumlah harus lebih dari nol.")
        return

    data_obat = INVENTARIS_OBAT[obat_ditemukan]
    stok_saat_ini = data_obat[3]

    if stok_saat_ini >= jumlah:
        # Kurangi stok
        data_obat[3] -= jumlah
        
        # Catat transaksi
        waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        LOG_TRANSAKSI.append({
            "waktu": waktu,
            "obat": obat_ditemukan,
            "jumlah": jumlah,
            "tipe": "Pengeluaran",
            "stok_sebelum": stok_saat_ini,
            "stok_sesudah": data_obat[3]
        })
        
        print(f"\n✅ Transaksi berhasil: {jumlah} unit {obat_ditemukan} telah dikeluarkan.")
        print(f"   Stok baru: {data_obat[3]}")
    else:
        print(f"\n⚠️ Transaksi gagal! Stok {obat_ditemukan} hanya tersisa {stok_saat_ini} unit.")

def tampilkan_log_transaksi():
    """Menampilkan riwayat transaksi."""
    print("\n--- 📜 Riwayat Transaksi Inventaris ---")
    if not LOG_TRANSAKSI:
        print("Tidak ada riwayat transaksi yang tercatat.")
        return

    print(f"| {'Waktu':<20} | {'Tipe':<12} | {'Nama Obat':<25} | {'Jumlah':<6} | {'Stok Sisa':<9} |")
    print("-" * 75)
    for log in LOG_TRANSAKSI:
        print(f"| {log['waktu']:<20} | {log['tipe']:<12} | {log['obat']:<25} | {log['jumlah']:<6} | {log['stok_sesudah']:<9} |")
    print("-" * 75)


def menu_utama():
    """Fungsi utama untuk menjalankan program inventaris."""
    print("\n=============================================")
    print("🏥 SISTEM INVENTARIS SEHAT SEDERHANA 💊")
    print("=============================================")
    
    while True:
        print("\n*Menu Utama:*")
        print("1. Tampilkan Inventaris Lengkap")
        print("2. Cari Detail Obat (Penjelasan & Dosis)")
        print("3. Lakukan Transaksi (Pengeluaran Obat)")
        print("4. Tampilkan Riwayat Transaksi")
        print("5. Keluar")
        
        pilihan = input("Masukkan pilihan Anda (1-5): ")

        if pilihan == '1':
            tampilkan_inventaris()
        elif pilihan == '2':
            nama = input("Masukkan nama obat yang ingin dicari detailnya: ")
            cari_obat(nama)
        elif pilihan == '3':
            lakukan_transaksi()
        elif pilihan == '4':
            tampilkan_log_transaksi()
        elif pilihan == '5':
            print("\nTerima kasih telah menggunakan Sistem Inventaris Sehat kami, Jaga Diri Jaga Kondisi Sesungguhnya Kesehatan adalah Nikmat yang Hakiki. Sampai jumpa! 👋")
            break
        else:
            print("❌ Pilihan tidak valid. Silakan masukkan angka 1 sampai 5.")

# Jalankan Program
if __name__ == " __main__":
    menu_utama()
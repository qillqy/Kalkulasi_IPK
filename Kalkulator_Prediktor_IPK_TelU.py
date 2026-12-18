# ============================================================================
# Tugas Besar Pengenalan Pemrograman: Kalkulator & Prediksi IPK Telkom University
# Berdasarkan Pedoman Akademik Universitas Telkom Tahun 2024
# (PU.022/AKD01/AKD-BPA/2024)
# ============================================================================

# ============================================================================
# Bagian 1: Data Mahasiswa, Nilai Sub-CLO, dan Daftar Mata Kuliah
# ============================================================================

# bobot nilai tiap sub-clo sesuai aturan
bobot_ujian = 0.125
bobot_quiz = 0.05
bobot_tugas = 0.075
maks_sks_antara = 9

# data mahasiswa
nama = "Budi Santoso"
nim = "103012400001"
jenjang = "S1"
kelas = "REGULER"
semester_selesai = 3
target_sks = 144
nilai_eprt = 405
tak_lulus = True

# status lulus tingkat 1 sampai 4 (sementara belum ada yang lulus dulu)
lulus_tingkat = [False, False, False, False]

# data 4 sub-clo buat matkul Pengenalan Pemrograman (CII1A3)
nilai_ujian = [88.0, 84.0, 86.0, 90.0]
nilai_quiz = [85.0, 80.0, 90.0, 88.0]
nilai_tugas = [90.0, 88.0, 85.0, 92.0]

# cek dulu nilai sub-clo valid gak (harus di antara 0 sampai 100)
data_valid = True
i = 0
while i < len(nilai_ujian) and data_valid == True:
    if nilai_ujian[i] < 0 or nilai_ujian[i] > 100:
        data_valid = False
    if nilai_quiz[i] < 0 or nilai_quiz[i] > 100:
        data_valid = False
    if nilai_tugas[i] < 0 or nilai_tugas[i] > 100:
        data_valid = False
    i = i + 1

# hitung nilai akhir (NSM) CII1A3 dari 4 sub-clo
nsm_cii1a3 = 0.0
total_bobot = 0.0
if data_valid == True:
    for i in range(len(nilai_ujian)):
        nilai_sub = (nilai_ujian[i] * bobot_ujian) + (nilai_quiz[i] * bobot_quiz) + (nilai_tugas[i] * bobot_tugas)
        nsm_cii1a3 = nsm_cii1a3 + nilai_sub
        total_bobot = total_bobot + bobot_ujian + bobot_quiz + bobot_tugas
    nsm_cii1a3 = round(nsm_cii1a3, 2)

# data mata kuliah dari semester 1 sampai 3 (disimpan pakai list biar sejajar urutannya)
# kalau nsm diisi -1 artinya kita langsung pakai nilai hurufnya aja
kode_mk = [
    "CII1A3", "MA1104", "FI1103", "CS1103", "CS1104", "UW1002",
    "CS1204", "MA1204", "CS1203", "CS1205", "UW1003", "UW1004",
    "MA1104", "CS2104", "CS2103", "CS2105", "CS2106"
]

nama_mk = [
    "Pengenalan Pemrograman", "Kalkulus I", "Fisika Dasar I",
    "Logika Matematika", "Sistem Digital", "Pendidikan Pancasila",
    "Algoritma & Struktur Data", "Kalkulus II", "Matematika Diskrit",
    "Organisasi Komputer", "Bahasa Inggris I", "Internalisasi Budaya",
    "Kalkulus I (Ulang)", "Basis Data", "Pemrograman Berorientasi Objek",
    "Jaringan Komputer", "Sistem Operasi"
]

semester_mk = [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3]
tingkat_mk = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2]
sks_mk = [4, 4, 3, 3, 4, 2, 4, 4, 3, 3, 3, 3, 4, 4, 4, 4, 4]

kategori_mk = [
    "MKWP", "MKWP", "MKWP", "MKWP", "MKWP", "MKWK",
    "MKWP", "MKWP", "MKWP", "MKWP", "MKWU", "IBPK",
    "MKWP", "MKWP", "MKWP", "MKWP", "MKWP"
]

jenis_mk = [
    "INDEKS_PRESTASI", "INDEKS_PRESTASI", "INDEKS_PRESTASI",
    "INDEKS_PRESTASI", "INDEKS_PRESTASI", "INDEKS_PRESTASI",
    "INDEKS_PRESTASI", "INDEKS_PRESTASI", "INDEKS_PRESTASI",
    "INDEKS_PRESTASI", "INDEKS_PRESTASI", "INDEKS_PRESTASI",
    "INDEKS_PRESTASI", "INDEKS_PRESTASI", "INDEKS_PRESTASI",
    "INDEKS_PRESTASI", "INDEKS_PRESTASI"
]

# cuma CII1A3 yang pakai angka NSM dari sub-clo, lainnya langsung pakai nilai huruf
nsm_mk = [
    nsm_cii1a3, -1.0, -1.0, -1.0, -1.0, -1.0,
    -1.0, -1.0, -1.0, -1.0, -1.0, -1.0,
    -1.0, -1.0, -1.0, -1.0, -1.0
]

huruf_mk = [
    "", "E", "C", "AB", "B", "D",
    "A", "B", "AB", "BC", "A", "AB",
    "B", "A", "AB", "B", "AB"
]

banyak_data = len(kode_mk)

print("Nama Mahasiswa:", nama, "(" + nim + ")")
print("Jenjang & Kelas:", jenjang, kelas)
print("Data Sub-CLO valid?:", data_valid, "| Total bobot:", round(total_bobot * 100, 1), "%")
print("Hasil NSM CII1A3:", nsm_cii1a3)
print("Total catatan pengambilan MK:", banyak_data)

# ============================================================================
# Bagian 2: Hitung Nilai Huruf, Kelulusan MK, IPS, IPT, IPK, dan Kuota SKS
# ============================================================================

# 1. ubah nilai jadi huruf dan angka mutu, terus cek lulus atau gak
angka_mk = []
lulus_mk = []

for i in range(banyak_data):
    nsm = nsm_mk[i]
    huruf = huruf_mk[i]
    angka = 0.0

    # kalau ada nilai NSM (>= 0), diubah dulu ke huruf dan angka mutu
    if nsm >= 0:
        if nsm > 85:
            huruf = "A"
            angka = 4.0
        elif nsm > 75:
            huruf = "AB"
            angka = 3.5
        elif nsm > 65:
            huruf = "B"
            angka = 3.0
        elif nsm > 60:
            huruf = "BC"
            angka = 2.5
        elif nsm > 50:
            huruf = "C"
            angka = 2.0
        elif nsm > 40:
            huruf = "D"
            angka = 1.0
        else:
            huruf = "E"
            angka = 0.0
        huruf_mk[i] = huruf
    else:
        # kalau langsung huruf, tinggal cari angka mutunya
        if huruf == "A":
            angka = 4.0
        elif huruf == "AB":
            angka = 3.5
        elif huruf == "B":
            angka = 3.0
        elif huruf == "BC":
            angka = 2.5
        elif huruf == "C":
            angka = 2.0
        elif huruf == "D":
            angka = 1.0
        else:
            angka = 0.0

    # cek lulus atau gak sesuai jenjang, tingkat, dan kategori MK
    tkt = tingkat_mk[i]
    kat = kategori_mk[i]
    lulus = False

    if jenjang == "S1":
        if tkt == 4 or kat == "MKWK" or kat == "IBPK":
            if angka >= 2.0:
                lulus = True
            else:
                lulus = False
        else:
            if angka >= 1.0:
                lulus = True
            else:
                lulus = False
    elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
        if angka >= 2.0:
            lulus = True
        else:
            lulus = False
    elif jenjang == "S3":
        if angka >= 3.0:
            lulus = True
        else:
            lulus = False

    angka_mk.append(angka)
    lulus_mk.append(lulus)

print("--- Contoh Hasil NSM dari 4 Sub-CLO ---")
print("MK:", kode_mk[0], "-", nama_mk[0])
print("NSM =", nsm_mk[0], "| Huruf =", huruf_mk[0], "| Angka =", angka_mk[0], "| Lulus =", lulus_mk[0])

# 2. ambil nilai terakhir kalau ada matkul yang diambil lebih dari sekali
kode_unik = []
nama_unik = []
semester_unik = []
tingkat_unik = []
sks_unik = []
kategori_unik = []
jenis_unik = []
huruf_unik = []
angka_unik = []
lulus_unik = []

for i in range(banyak_data):
    kode_sekarang = kode_mk[i]
    ketemu = False
    posisi = -1
    j = 0

    # cari dulu apakah kode matkul ini udah pernah dimasukin sebelumnya
    while j < len(kode_unik) and ketemu == False:
        if kode_unik[j] == kode_sekarang:
            ketemu = True
            posisi = j
        j = j + 1

    if ketemu == False:
        # belum ada, berarti langsung tambahin ke list unik
        kode_unik.append(kode_mk[i])
        nama_unik.append(nama_mk[i])
        semester_unik.append(semester_mk[i])
        tingkat_unik.append(tingkat_mk[i])
        sks_unik.append(sks_mk[i])
        kategori_unik.append(kategori_mk[i])
        jenis_unik.append(jenis_mk[i])
        huruf_unik.append(huruf_mk[i])
        angka_unik.append(angka_mk[i])
        lulus_unik.append(lulus_mk[i])
    else:
        # udah pernah ada, timpa pakai nilai dari semester yang lebih baru
        if semester_mk[i] >= semester_unik[posisi]:
            nama_unik[posisi] = nama_mk[i]
            semester_unik[posisi] = semester_mk[i]
            tingkat_unik[posisi] = tingkat_mk[i]
            sks_unik[posisi] = sks_mk[i]
            kategori_unik[posisi] = kategori_mk[i]
            jenis_unik[posisi] = jenis_mk[i]
            huruf_unik[posisi] = huruf_mk[i]
            angka_unik[posisi] = angka_mk[i]
            lulus_unik[posisi] = lulus_mk[i]

banyak_mk_unik = len(kode_unik)

# 3. hitung IPS tiap semester
print()
print("--- Hasil IPS per Semester ---")
daftar_ips = []
daftar_sks_smt = []
ips_terakhir = 0.0

for smt in range(1, semester_selesai + 1):
    total_mutu_smt = 0.0
    total_sks_smt = 0
    for i in range(banyak_data):
        if semester_mk[i] == smt and jenis_mk[i] == "INDEKS_PRESTASI":
            total_mutu_smt = total_mutu_smt + (sks_mk[i] * angka_mk[i])
            total_sks_smt = total_sks_smt + sks_mk[i]

    if total_sks_smt > 0:
        ips = round(total_mutu_smt / total_sks_smt, 2)
    else:
        ips = 0.0

    daftar_ips.append(ips)
    daftar_sks_smt.append(total_sks_smt)
    ips_terakhir = ips
    print("Semester", smt, ": IPS =", ips, "(Total", total_sks_smt, "SKS)")

# 4. hitung IPT per tingkat (tingkat 1 dan 2)
print()
print("--- Hasil IPT per Tingkat ---")
daftar_ipt = []
daftar_sks_tkt = []

for tkt in range(1, 3):
    total_mutu_tkt = 0.0
    total_sks_tkt = 0
    for i in range(banyak_mk_unik):
        if tingkat_unik[i] == tkt and jenis_unik[i] == "INDEKS_PRESTASI":
            total_mutu_tkt = total_mutu_tkt + (sks_unik[i] * angka_unik[i])
            total_sks_tkt = total_sks_tkt + sks_unik[i]

    if total_sks_tkt > 0:
        ipt = round(total_mutu_tkt / total_sks_tkt, 2)
    else:
        ipt = 0.0

    daftar_ipt.append(ipt)
    daftar_sks_tkt.append(total_sks_tkt)
    print("Tingkat", tkt, ": IPT =", ipt, "(Total", total_sks_tkt, "SKS)")

# 5. hitung IPK (cuma dari matkul yang lulus dan nilai terakhir)
total_mutu_ipk = 0.0
sks_lulus = 0
jumlah_mk_lulus = 0

for i in range(banyak_mk_unik):
    if lulus_unik[i] == True and jenis_unik[i] == "INDEKS_PRESTASI":
        total_mutu_ipk = total_mutu_ipk + (sks_unik[i] * angka_unik[i])
        sks_lulus = sks_lulus + sks_unik[i]
        jumlah_mk_lulus = jumlah_mk_lulus + 1

if sks_lulus > 0:
    ipk = round(total_mutu_ipk / sks_lulus, 2)
else:
    ipk = 0.0

# 6. cek jatah maksimal SKS semester depan
semester_depan = semester_selesai + 1
if jenjang == "D3" or jenjang == "S1" or jenjang == "D4":
    if semester_depan <= 2:
        kuota_sks = 20
    elif ips_terakhir > 3.00:
        kuota_sks = 24
    else:
        kuota_sks = 20
elif jenjang == "S2" or jenjang == "S3":
    if ips_terakhir > 3.50:
        kuota_sks = 24
    else:
        kuota_sks = 20
else:
    kuota_sks = 20

print()
print("--- Ringkasan IPK & Kuota SKS ---")
print("IPK sekarang:", ipk)
print("Total SKS lulus:", sks_lulus, "dari", target_sks, "SKS")
print("Total nilai mutu:", round(total_mutu_ipk, 2))
print("Jumlah MK lulus:", jumlah_mk_lulus, "dari", banyak_mk_unik, "MK")
print("Kuota SKS Semester", semester_depan, "(IPS kemarin =", ips_terakhir, "): Maksimal", kuota_sks, "SKS")

# ============================================================================
# Bagian 3: Hitungan Statistika Dasar Nilai dan IPS
# ============================================================================

# 1. hitung jumlah masing-masing nilai huruf (distribusi frekuensi)
daftar_huruf = ["A", "AB", "B", "BC", "C", "D", "E"]
jumlah_huruf = [0, 0, 0, 0, 0, 0, 0]

for i in range(banyak_mk_unik):
    h = huruf_unik[i]
    for k in range(len(daftar_huruf)):
        if h == daftar_huruf[k]:
            jumlah_huruf[k] = jumlah_huruf[k] + 1

print("--- 1. Jumlah Masing-Masing Nilai Huruf ---")
for k in range(len(daftar_huruf)):
    persen = round((jumlah_huruf[k] / banyak_mk_unik) * 100, 1)
    # bikin gambar batang sederhana pakai tanda #
    batang = ""
    for b in range(jumlah_huruf[k]):
        batang = batang + "#"
    print("Nilai", daftar_huruf[k], ":", jumlah_huruf[k], "MK (", persen, "%) |", batang)

# 2. cari modus (nilai huruf yang paling sering muncul)
paling_banyak = 0
for k in range(len(jumlah_huruf)):
    if jumlah_huruf[k] > paling_banyak:
        paling_banyak = jumlah_huruf[k]

modus = ""
for k in range(len(daftar_huruf)):
    if jumlah_huruf[k] == paling_banyak:
        if modus == "":
            modus = daftar_huruf[k]
        else:
            modus = modus + ", " + daftar_huruf[k]

# 3. cari rata-rata, nilai terkecil, terbesar, dan range dari nilai angka (NAM)
total_angka = 0.0
nilai_min = angka_unik[0]
nilai_max = angka_unik[0]

for i in range(banyak_mk_unik):
    n = angka_unik[i]
    total_angka = total_angka + n
    if n < nilai_min:
        nilai_min = n
    if n > nilai_max:
        nilai_max = n

rata_rata_nam = total_angka / banyak_mk_unik
range_nam = nilai_max - nilai_min

# 4. cari median (salin dulu nilainya terus urutkan dari kecil ke besar)
angka_urut = []
for i in range(banyak_mk_unik):
    angka_urut.append(angka_unik[i])

# urutkan manual dengan cara tukar-tukar angka yang sebelahan (bubble sort)
masih_tukar = True
batas = len(angka_urut) - 1
while masih_tukar == True and batas >= 1:
    masih_tukar = False
    for i in range(batas):
        if angka_urut[i] > angka_urut[i + 1]:
            sementara = angka_urut[i]
            angka_urut[i] = angka_urut[i + 1]
            angka_urut[i + 1] = sementara
            masih_tukar = True
    batas = batas - 1

tengah = banyak_mk_unik // 2
if banyak_mk_unik % 2 == 1:
    median_nam = angka_urut[tengah]
else:
    median_nam = (angka_urut[tengah - 1] + angka_urut[tengah]) / 2

# 5. hitung variansi dan standar deviasi nilai angka
jumlah_kuadrat = 0.0
for i in range(banyak_mk_unik):
    selisih = angka_unik[i] - rata_rata_nam
    jumlah_kuadrat = jumlah_kuadrat + (selisih * selisih)

variansi_nam = jumlah_kuadrat / banyak_mk_unik
std_dev_nam = variansi_nam ** 0.5

if std_dev_nam < 0.40:
    ket_sebaran = "Sangat konsisten (nilai antar MK hampir sama semua)"
elif std_dev_nam <= 0.75:
    ket_sebaran = "Cukup konsisten (ada beberapa MK yang nilainya agak turun)"
else:
    ket_sebaran = "Naik turun / fluktuatif (beda nilai antar MK lumayan jauh)"

print()
print("--- 2. Statistika Nilai Angka (NAM) ---")
print("Rata-rata NAM biasa:", round(rata_rata_nam, 2))
print("IPK (rata-rata pakai bobot SKS & MK lulus):", ipk)
print("Median NAM (nilai tengah):", round(median_nam, 2))
print("Modus (nilai paling sering muncul):", modus, "(sebanyak", paling_banyak, "kali)")
print("Nilai terkecil:", nilai_min, "| Nilai terbesar:", nilai_max, "| Range:", range_nam)
print("Variansi:", round(variansi_nam, 4), "| Standar deviasi:", round(std_dev_nam, 2))
print("Keterangan sebaran:", ket_sebaran)

# 6. statistika IPS tiap semester dan hitung garis tren (regresi linear sederhana)
banyak_smt = len(daftar_ips)
total_ips = 0.0
ips_min = daftar_ips[0]
ips_max = daftar_ips[0]

for i in range(banyak_smt):
    if daftar_ips[i] < ips_min:
        ips_min = daftar_ips[i]
    if daftar_ips[i] > ips_max:
        ips_max = daftar_ips[i]
    total_ips = total_ips + daftar_ips[i]

rata_ips = total_ips / banyak_smt
range_ips = ips_max - ips_min

jumlah_kuadrat_ips = 0.0
for i in range(banyak_smt):
    beda = daftar_ips[i] - rata_ips
    jumlah_kuadrat_ips = jumlah_kuadrat_ips + (beda * beda)

variansi_ips = jumlah_kuadrat_ips / banyak_smt
std_dev_ips = variansi_ips ** 0.5

# regresi linear: x = nomor semester (1, 2, 3), y = IPS
total_x = 0.0
for i in range(banyak_smt):
    total_x = total_x + (i + 1)
rata_x = total_x / banyak_smt
rata_y = rata_ips

bagian_atas = 0.0
bagian_bawah = 0.0
for i in range(banyak_smt):
    x = i + 1
    y = daftar_ips[i]
    bagian_atas = bagian_atas + ((x - rata_x) * (y - rata_y))
    bagian_bawah = bagian_bawah + ((x - rata_x) * (x - rata_x))

if bagian_bawah > 0:
    kemiringan = bagian_atas / bagian_bawah
else:
    kemiringan = 0.0

konstanta = rata_y - (kemiringan * rata_x)

# coba prediksi IPS semester selanjutnya
smt_berikut = semester_selesai + 1
prediksi_ips = konstanta + (kemiringan * smt_berikut)

# dibatasi biar gak lewat dari 4.00 atau kurang dari 0.00
if prediksi_ips > 4.0:
    prediksi_ips = 4.0
elif prediksi_ips < 0.0:
    prediksi_ips = 0.0

if kemiringan > 0.05:
    arah_tren = "Tren Meningkat (nilai makin bagus tiap semester)"
elif kemiringan < -0.05:
    arah_tren = "Tren Menurun (harus lebih semangat lagi belajarnya)"
else:
    arah_tren = "Tren Stabil"

print()
print("--- 3. Statistika IPS & Tren Semester ---")
print("Daftar IPS Semester 1 sampai", banyak_smt, ":", daftar_ips)
print("Rata-rata IPS:", round(rata_ips, 2), "| Min:", ips_min, "| Max:", ips_max, "| Range:", round(range_ips, 2))
print("Variansi IPS:", round(variansi_ips, 4), "| Standar deviasi IPS:", round(std_dev_ips, 2))
print("Rumus garis tren: IPS =", round(konstanta, 2), "+", round(kemiringan, 2), "* Semester")
print("Arah tren:", arah_tren)
print("Perkiraan IPS Semester", smt_berikut, ":", round(prediksi_ips, 2))

# ============================================================================
# Bagian 4: Prediksi Nilai dan Simulasi Rencana Kuliah
# ============================================================================

# 1. prediksi nilai dari sisa sub-clo
print("--- 1. Prediksi Target Nilai dari Sisa Sub-CLO ---")
# ceritanya baru kelar Sub-CLO 1 sama 2 (50% bobot)
ujian_sudah = [80.0, 74.0]
quiz_sudah = [78.0, 76.0]
tugas_sudah = [82.0, 80.0]

skor_sudah = 0.0
bobot_sudah = 0.0
for i in range(len(ujian_sudah)):
    skor_sudah = skor_sudah + (ujian_sudah[i] * bobot_ujian) + (quiz_sudah[i] * bobot_quiz) + (tugas_sudah[i] * bobot_tugas)
    bobot_sudah = bobot_sudah + bobot_ujian + bobot_quiz + bobot_tugas

sisa_bobot = round(1.0 - bobot_sudah, 4)

target_huruf = ["A", "AB", "B"]
batas_nilai = [85.0, 75.0, 65.0]

for i in range(len(target_huruf)):
    huruf_t = target_huruf[i]
    # karena syaratnya lebih besar dari batas (> 85, > 75, > 65), kita tambah 0.01
    minimal_nsm = batas_nilai[i] + 0.01

    if sisa_bobot <= 0:
        rata_butuh = 0.0
        if skor_sudah >= minimal_nsm:
            ket = "Target sudah tercapai"
        else:
            ket = "Tidak tercapai (semua nilai sudah masuk)"
    else:
        rata_butuh = (minimal_nsm - skor_sudah) / sisa_bobot
        if rata_butuh <= 0:
            rata_butuh = 0.0
            ket = "Sudah pasti tercapai"
        elif rata_butuh > 100:
            ket = "Tidak mungkin tercapai (butuh nilai > 100)"
        elif rata_butuh > 85:
            ket = "Sangat menantang"
        elif rata_butuh > 70:
            ket = "Realistis"
        else:
            ket = "Aman / mudah dicapai"

    print("Target", huruf_t, "| Terkumpul:", round(skor_sudah, 2), "dari", round(bobot_sudah * 100), "% | Sisa butuh rata-rata >=", round(rata_butuh, 2), "->", ket)

# 2. simulasi rencana semester 4 (reguler)
print()
print("--- 2. Simulasi Rencana Semester 4 & Semester Antara ---")
rencana_sks = [4, 4, 4, 3, 3, 3]
rencana_huruf = ["A", "AB", "A", "AB", "A", "A"]

# a) cek semester reguler dulu
total_sks_ren = 0
total_mutu_ren = 0.0
sks_lulus_ren = 0
mutu_lulus_ren = 0.0

for i in range(len(rencana_sks)):
    s = rencana_sks[i]
    h = rencana_huruf[i]
    if h == "A":
        na = 4.0
    elif h == "AB":
        na = 3.5
    elif h == "B":
        na = 3.0
    elif h == "BC":
        na = 2.5
    elif h == "C":
        na = 2.0
    elif h == "D":
        na = 1.0
    else:
        na = 0.0

    total_sks_ren = total_sks_ren + s
    total_mutu_ren = total_mutu_ren + (s * na)
    if na >= 1.0:
        sks_lulus_ren = sks_lulus_ren + s
        mutu_lulus_ren = mutu_lulus_ren + (s * na)

if total_sks_ren > kuota_sks:
    print("[Semester Reguler] Ditolak! Rencana", total_sks_ren, "SKS melebihi kuota", kuota_sks, "SKS")
else:
    ips_ren = round(total_mutu_ren / total_sks_ren, 2)
    mutu_lama = ipk * sks_lulus
    sks_gabung = sks_lulus + sks_lulus_ren
    ipk_baru = round((mutu_lama + mutu_lulus_ren) / sks_gabung, 2)
    selisih_ipk = round(ipk_baru - ipk, 2)
    print("[Semester Reguler] Boleh diambil (sesuai kuota SKS)")
    print("Rencana SKS:", total_sks_ren, "/", kuota_sks, "SKS | Perkiraan IPS:", ips_ren)
    print("Perkiraan IPK:", ipk, "->", ipk_baru, "(selisih:", selisih_ipk, ")")

# b) coba cek semester antara kalau ambil 3 MK pertama (4 + 4 + 4 = 12 SKS)
total_sks_antara = 0
total_mutu_antara = 0.0
sks_lulus_antara = 0
mutu_lulus_antara = 0.0

for i in range(3):
    s = rencana_sks[i]
    h = rencana_huruf[i]
    if h == "A":
        na = 4.0
    elif h == "AB":
        na = 3.5
    elif h == "B":
        na = 3.0
    elif h == "BC":
        na = 2.5
    elif h == "C":
        na = 2.0
    elif h == "D":
        na = 1.0
    else:
        na = 0.0

    total_sks_antara = total_sks_antara + s
    total_mutu_antara = total_mutu_antara + (s * na)
    if na >= 1.0:
        sks_lulus_antara = sks_lulus_antara + s
        mutu_lulus_antara = mutu_lulus_antara + (s * na)

if total_sks_antara > maks_sks_antara:
    print("[Semester Antara] Ditolak! Total", total_sks_antara, "SKS melebihi batas Semester Antara (", maks_sks_antara, "SKS)")
else:
    ips_antara = round(total_mutu_antara / total_sks_antara, 2)
    mutu_lama = ipk * sks_lulus
    ipk_baru_antara = round((mutu_lama + mutu_lulus_antara) / (sks_lulus + sks_lulus_antara), 2)
    selisih_antara = round(ipk_baru_antara - ipk, 2)
    print("[Semester Antara] Boleh diambil, total", total_sks_antara, "SKS | Perkiraan IPS:", ips_antara)
    print("Perkiraan IPK:", ipk, "->", ipk_baru_antara, "(selisih:", selisih_antara, ")")

# 3. simulasi mengulang mata kuliah
print()
print("--- 3. Simulasi Mengulang Mata Kuliah ---")
kasus_judul = [
    "Kasus 1 (FI1103 dari C jadi A, Tkt 1 belum lulus)",
    "Kasus 2 (CS1104 dari B jadi C, nilai malah turun)",
    "Kasus 3 (FI1103 tapi ceritanya Tkt 1 sudah lulus)"
]
kasus_kode = ["FI1103", "CS1104", "FI1103"]
kasus_huruf_baru = ["A", "C", "A"]
kasus_tkt1_lulus = [False, False, True]

for k in range(len(kasus_kode)):
    kode_dicari = kasus_kode[k]
    huruf_baru = kasus_huruf_baru[k]
    tkt1_lulus_uji = kasus_tkt1_lulus[k]

    # cari posisi matkul di daftar unik pakai while
    ketemu = False
    pos = -1
    p = 0
    while p < banyak_mk_unik and ketemu == False:
        if kode_unik[p] == kode_dicari:
            ketemu = True
            pos = p
        p = p + 1

    if ketemu == False:
        print(kasus_judul[k], "-> Mata kuliah tidak ditemukan")
    else:
        tkt_mk = tingkat_unik[pos]
        if tkt_mk == 1:
            cek_lulus_tkt = tkt1_lulus_uji
        else:
            cek_lulus_tkt = lulus_tingkat[tkt_mk - 1]

        # aturan Pasal 40 ayat 18: gak boleh ulang MK yang udah lulus kalau tingkatnya udah lulus
        if lulus_unik[pos] == True and cek_lulus_tkt == True:
            print(kasus_judul[k], "-> DITOLAK (Pasal 40 ayat 18):", nama_unik[pos], "sudah lulus dan Tingkat", tkt_mk, "juga sudah lulus")
        else:
            # ubah huruf baru ke angka
            if huruf_baru == "A":
                angka_baru = 4.0
            elif huruf_baru == "AB":
                angka_baru = 3.5
            elif huruf_baru == "B":
                angka_baru = 3.0
            elif huruf_baru == "BC":
                angka_baru = 2.5
            elif huruf_baru == "C":
                angka_baru = 2.0
            elif huruf_baru == "D":
                angka_baru = 1.0
            else:
                angka_baru = 0.0

            # cek lulus gak nilai barunya (sesuai aturan semua jenjang di Pseudocode 1.3)
            if jenjang == "S1":
                if tkt_mk == 4 or kategori_unik[pos] == "MKWK" or kategori_unik[pos] == "IBPK":
                    if angka_baru >= 2.0:
                        lulus_baru = True
                    else:
                        lulus_baru = False
                else:
                    if angka_baru >= 1.0:
                        lulus_baru = True
                    else:
                        lulus_baru = False
            elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
                if angka_baru >= 2.0:
                    lulus_baru = True
                else:
                    lulus_baru = False
            elif jenjang == "S3":
                if angka_baru >= 3.0:
                    lulus_baru = True
                else:
                    lulus_baru = False
            else:
                lulus_baru = False

            sks_nya = sks_unik[pos]
            angka_lama = angka_unik[pos]

            # hitung IPK baru pakai nilai terakhir
            if lulus_unik[pos] == True:
                if lulus_baru == True:
                    mutu_baru = total_mutu_ipk - (sks_nya * angka_lama) + (sks_nya * angka_baru)
                    sks_baru = sks_lulus
                else:
                    mutu_baru = total_mutu_ipk - (sks_nya * angka_lama)
                    sks_baru = sks_lulus - sks_nya
            else:
                if lulus_baru == True:
                    mutu_baru = total_mutu_ipk + (sks_nya * angka_baru)
                    sks_baru = sks_lulus + sks_nya
                else:
                    mutu_baru = total_mutu_ipk
                    sks_baru = sks_lulus

            ipk_hasil = round(mutu_baru / sks_baru, 2)
            selisih = round(ipk_hasil - ipk, 2)

            if angka_baru < angka_lama:
                pesan = "Hati-hati! Nilai terakhir yang dipakai (Pasal 40 ayat 17), IPK jadi turun " + str(selisih)
            elif angka_baru == angka_lama:
                pesan = "Nilainya sama, IPK tetap"
            else:
                pesan = "Bagus! Ulang dari " + huruf_unik[pos] + " ke " + huruf_baru + " bikin IPK naik +" + str(selisih)

            print(kasus_judul[k])
            print("   IPK:", ipk, "->", ipk_hasil, "|", pesan)

# ============================================================================
# Bagian 5: Evaluasi Kelulusan Tingkat, Surat Peringatan, Predikat, dan Prioritas Ulang MK
# ============================================================================

# 1. cek kelulusan tingkat 1 dan tingkat 2
print("--- 1. Cek Kelulusan Tingkat 1 & Tingkat 2 ---")
syarat_eprt = [370, 410, 427, 450]
hasil_lulus_tkt = [False, False]

for tkt in range(1, 3):
    jumlah_mk_tkt = 0
    daftar_belum_lulus = ""
    banyak_belum_lulus = 0

    for i in range(banyak_mk_unik):
        if tingkat_unik[i] == tkt:
            jumlah_mk_tkt = jumlah_mk_tkt + 1
            if lulus_unik[i] == False:
                banyak_belum_lulus = banyak_belum_lulus + 1
                teks = kode_unik[i] + " (" + huruf_unik[i] + ")"
                if daftar_belum_lulus == "":
                    daftar_belum_lulus = teks
                else:
                    daftar_belum_lulus = daftar_belum_lulus + ", " + teks

    ipt_nya = daftar_ipt[tkt - 1]
    min_eprt = syarat_eprt[tkt - 1]

    if banyak_belum_lulus == 0 and jumlah_mk_tkt > 0:
        mk_ok = True
    else:
        mk_ok = False

    if ipt_nya >= 2.0:
        ipt_ok = True
    else:
        ipt_ok = False

    if nilai_eprt >= min_eprt:
        eprt_ok = True
    else:
        eprt_ok = False

    if tkt == 1:
        tak_ok = tak_lulus
    else:
        tak_ok = True

    if mk_ok == True and ipt_ok == True and eprt_ok == True and tak_ok == True:
        lulus_tkt = True
    else:
        lulus_tkt = False

    hasil_lulus_tkt[tkt - 1] = lulus_tkt
    lulus_tingkat[tkt - 1] = lulus_tkt
    print("Tingkat", tkt, "| IPT:", ipt_nya, "| EPrT:", nilai_eprt, "/", min_eprt, "| Lulus:", lulus_tkt)

    if lulus_tkt == True:
        print("  - Semua syarat tingkat sudah terpenuhi")
    else:
        if mk_ok == False:
            print("  - Masih ada MK belum lulus:", daftar_belum_lulus)
        if ipt_ok == False:
            print("  - IPT masih kurang dari 2.00")
        if eprt_ok == False:
            print("  - Nilai EPrT (", nilai_eprt, ") masih kurang dari batas minimal (", min_eprt, ")")
        if tak_ok == False:
            print("  - Syarat TAK Tingkat 1 belum lulus")

# 2. cek deteksi surat peringatan (SP-1 sampai SPA)
print()
print("--- 2. Cek Surat Peringatan (SP-1 s.d. SPA) ---")
sp_judul = [
    "Kondisi Budi sekarang (Awal Smt 4, Tkt 1 belum lulus)",
    "Misal Tkt 1 sudah lulus di Awal Smt 4",
    "Contoh kondisi bahaya (Akhir Smt 8, SKS baru 74)"
]
sp_smt = [semester_selesai + 1, 4, 8]
sp_ipk = [ipk, ipk, 2.40]
sp_sks = [sks_lulus, sks_lulus, 74]
sp_tkt1 = [hasil_lulus_tkt[0], True, True]

for k in range(len(sp_judul)):
    s = sp_smt[k]
    i_ipk = sp_ipk[k]
    i_sks = sp_sks[k]
    t1 = sp_tkt1[k]

    if jenjang == "S1" or jenjang == "D4":
        if s > 12:
            status_sp = "SPA (Masa perpanjangan - harus sidang akademik UPPS)"
        elif s == 12:
            status_sp = "SP-3 Masa Studi Tambahan (Akhir Smt 11 / IPK < 2.00)"
        elif s == 11:
            status_sp = "SP-2 Masa Studi Tambahan (Akhir Smt 10 / IPK < 2.00)"
        elif s == 10:
            status_sp = "SP-1 Masa Studi Tambahan (Akhir Smt 9 / IPK < 2.00)"
        elif s >= 8 and (t1 == False or i_sks < 80 or i_ipk < 2.0):
            status_sp = "SPA Masa Studi Normal (Akhir Smt 8: cek Tkt 1, SKS >= 80, IPK >= 2.00)"
        elif s == 5 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-3 Masa Studi Normal (Awal Smt 5: belum lulus Tkt 1 atau IPK < 2.00)"
        elif s == 4 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-2 Masa Studi Normal (Awal Smt 4: belum lulus Tkt 1 atau IPK < 2.00)"
        elif s == 3 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-1 Masa Studi Normal (Awal Smt 3: belum lulus Tkt 1 atau IPK < 2.00)"
        elif i_ipk < 2.0:
            status_sp = "Waspada (IPK di bawah 2.00)"
        else:
            status_sp = "Aman (tidak kena surat peringatan)"
    elif jenjang == "D3":
        if s > 8:
            status_sp = "SPA (Masa perpanjangan D3)"
        elif s == 8:
            status_sp = "SP-1 Masa Studi Tambahan D3"
        elif s >= 6 and (t1 == False or i_ipk < 2.0):
            status_sp = "SPA Masa Studi Normal D3"
        elif s == 5 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-3 Masa Studi Normal D3"
        elif s == 4 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-2 Masa Studi Normal D3"
        elif s == 3 and (t1 == False or i_ipk < 2.0):
            status_sp = "SP-1 Masa Studi Normal D3"
        elif i_ipk < 2.0:
            status_sp = "Waspada (IPK di bawah 2.00)"
        else:
            status_sp = "Aman (tidak kena surat peringatan)"
    else:
        if i_ipk < 3.0:
            status_sp = "Waspada (IPK S2/S3 di bawah 3.00)"
        else:
            status_sp = "Aman (tidak kena surat peringatan)"

    print(sp_judul[k])
    print("  ->", status_sp)

# 3. cek predikat kelulusan (Pasal 7)
print()
print("--- 3. Perkiraan Predikat Kelulusan (Pasal 7) ---")
pred_judul = [
    "Lulus 8 semester dengan IPK Budi sekarang",
    "IPK 3.60 lulus 8 semester (syarat tambahan aman)",
    "IPK 3.60 lulus 8 semester (syarat tambahan belum terpenuhi)",
    "IPK 3.60 tapi lulusnya 9 semester"
]
pred_ipk = [ipk, 3.60, 3.60, 3.60]
pred_smt = [8, 8, 8, 9]
pred_syarat = [True, True, False, True]

for k in range(len(pred_judul)):
    p_ipk = pred_ipk[k]
    p_smt = pred_smt[k]
    syarat_ok = pred_syarat[k]

    if jenjang == "S1" or jenjang == "D4" or jenjang == "D3":
        if jenjang == "D3":
            batas_normal = 6
        else:
            batas_normal = 8

        if p_ipk < 2.0:
            predikat = "Belum memenuhi syarat lulus (IPK < 2.00)"
        elif p_ipk >= 3.91 and p_smt <= batas_normal:
            if syarat_ok == True:
                predikat = "Sempurna (Summa Cumlaude)"
            else:
                predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat sesuai Pasal 7 ayat 4"
        elif p_ipk >= 3.51 and p_smt <= batas_normal:
            if syarat_ok == True:
                predikat = "Dengan Pujian (Cumlaude)"
            else:
                predikat = "Sangat Memuaskan - turun 1 tingkat sesuai Pasal 7 ayat 4"
        elif p_ipk >= 3.01:
            predikat = "Sangat Memuaskan"
        elif p_ipk >= 2.76:
            predikat = "Memuaskan"
        else:
            predikat = "Lulus (IPK 2.00 - 2.75)"
    else:
        if p_ipk < 3.0:
            predikat = "Belum memenuhi syarat lulus (IPK < 3.00)"
        elif p_ipk >= 3.96 and ((jenjang == "S2" and p_smt <= 4) or (jenjang == "S3" and p_smt <= 6)):
            if syarat_ok == True:
                predikat = "Sempurna (Summa Cumlaude)"
            else:
                predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat sesuai Pasal 7 ayat 4"
        elif p_ipk >= 3.76 and ((jenjang == "S2" and p_smt <= 4) or (jenjang == "S3" and p_smt <= 8)):
            if syarat_ok == True:
                predikat = "Dengan Pujian (Cumlaude)"
            else:
                predikat = "Sangat Memuaskan - turun 1 tingkat sesuai Pasal 7 ayat 4"
        elif p_ipk >= 3.51:
            predikat = "Sangat Memuaskan"
        elif p_ipk >= 3.26:
            predikat = "Memuaskan"
        else:
            predikat = "Lulus (IPK 3.00 - 3.25)"

    print(pred_judul[k], "->", predikat)

# 4. daftar prioritas mata kuliah yang perlu diulang / diperbaiki
print()
print("--- 4. Daftar Prioritas Perbaikan Mata Kuliah ---")
wajib_ulang = []
saran_ulang = []
tambah_mutu = []

for i in range(banyak_mk_unik):
    if jenis_unik[i] == "INDEKS_PRESTASI":
        if lulus_unik[i] == False:
            wajib_ulang.append(i)
        else:
            tkt_nya = tingkat_unik[i]
            # cuma boleh disarankan ulang kalau nilainya < B (3.0) dan tingkatnya belum lulus
            if angka_unik[i] < 3.0 and lulus_tingkat[tkt_nya - 1] == False:
                potensi = round(sks_unik[i] * (4.0 - angka_unik[i]), 2)
                saran_ulang.append(i)
                tambah_mutu.append(potensi)

# urutkan saran perbaikan dari dampak tambah mutu paling besar ke kecil (tukar-tukar manual)
masih_tukar = True
batas = len(tambah_mutu) - 1
while masih_tukar == True and batas >= 1:
    masih_tukar = False
    for i in range(batas):
        if tambah_mutu[i] < tambah_mutu[i + 1]:
            # tukar nilai dampaknya
            tmp = tambah_mutu[i]
            tambah_mutu[i] = tambah_mutu[i + 1]
            tambah_mutu[i + 1] = tmp
            # tukar posisi matkulnya juga biar gak ketukar
            tmp2 = saran_ulang[i]
            saran_ulang[i] = saran_ulang[i + 1]
            saran_ulang[i + 1] = tmp2
            masih_tukar = True
    batas = batas - 1

print("Prioritas 1 (Wajib Ulang karena tidak lulus):")
for k in range(len(wajib_ulang)):
    idx = wajib_ulang[k]
    print("  *", kode_unik[idx], "-", nama_unik[idx], "(", sks_unik[idx], "SKS) | Nilai:", huruf_unik[idx])

print("Prioritas 2 (Boleh diulang buat naikin IPK, urut dari dampak terbesar):")
for k in range(len(saran_ulang)):
    idx = saran_ulang[k]
    print("  *", kode_unik[idx], "-", nama_unik[idx], "(Tkt", tingkat_unik[idx], ",", sks_unik[idx], "SKS) | Nilai:", huruf_unik[idx], "| Kalau jadi A nambah mutu: +", tambah_mutu[k])

# ============================================================================
# Bagian 6: Hitung Target IPK dan Rekomendasi Nilai
# ============================================================================

daftar_target_nama = ["CUMLAUDE", "SUMMA CUMLAUDE", "TARGET SENDIRI"]
daftar_target_ipk = [3.51, 3.91, 3.65]
daftar_target_smt = [8, 8, 8]

sisa_sks = target_sks - sks_lulus
mutu_sekarang = ipk * sks_lulus
mk_per_smt = 6
sks_per_mk = 3

for t in range(len(daftar_target_nama)):
    nama_t = daftar_target_nama[t]
    target_ipk = daftar_target_ipk[t]
    target_smt = daftar_target_smt[t]

    # hitung IPK paling tinggi yang mungkin dicapai kalau sisa SKS dapat A semua
    ipk_maks = round((mutu_sekarang + (4.0 * sisa_sks)) / target_sks, 2)

    # hitung IPS minimal yang harus dikejar di sisa SKS
    mutu_butuh = (target_ipk * target_sks) - mutu_sekarang
    ips_butuh = round(mutu_butuh / sisa_sks, 2)

    if ips_butuh > 4.0:
        status_target = "Tidak mungkin cuma dari sisa SKS (harus ulang MK lama atau turunin target)"
    elif ips_butuh > 3.75:
        status_target = "Sangat menantang (hampir semua matkul harus A, sisanya AB)"
    elif ips_butuh > 3.50:
        status_target = "Menantang (harus konsisten dapat A dan AB)"
    elif ips_butuh > 3.00:
        status_target = "Realistis (mayoritas AB dan B, jaga IPS > 3.00 biar dapat 24 SKS)"
    elif ips_butuh > 0:
        status_target = "Sangat realistis / aman"
    else:
        ips_butuh = 0.0
        status_target = "Target sudah tercapai!"

    # cek cukup gak sisa semesternya sama kuota SKS
    sisa_smt = target_smt - semester_selesai
    if sisa_smt <= 0:
        status_kuota = "Target semesternya sudah lewat"
    else:
        rata_sks = round(sisa_sks / sisa_smt, 1)
        if ips_butuh > 3.0:
            kuota_nanti = 24
        else:
            kuota_nanti = 20

        smt_setelahnya = sisa_smt - 1
        if smt_setelahnya < 0:
            smt_setelahnya = 0

        total_kapasitas = kuota_sks + (smt_setelahnya * kuota_nanti)
        if sisa_sks <= total_kapasitas:
            status_kuota = "Cukup (rata-rata " + str(rata_sks) + " SKS/smt, kapasitasnya " + str(total_kapasitas) + " SKS)"
        else:
            kurang = sisa_sks - total_kapasitas
            status_kuota = "Kurang " + str(kurang) + " SKS (kejar kuota 24 SKS atau ambil Semester Antara)"

    # cari contoh kombinasi nilai paling ringan per semester (misal 6 MK @ 3 SKS = 18 SKS)
    saran_nilai = ""
    if ips_butuh > 4.0:
        saran_nilai = "Tidak ada kombinasi yang bisa (butuh IPS di atas 4.00)"
    elif ips_butuh <= 2.0:
        saran_nilai = "Minimal semua 6 MK (18 SKS) dapat nilai C (2.0)"
    elif ips_butuh <= 3.0:
        ketemu = False
        n_b = 0
        while n_b <= mk_per_smt and ketemu == False:
            n_bc = 0
            while n_bc <= (mk_per_smt - n_b) and ketemu == False:
                n_c = mk_per_smt - n_b - n_bc
                ips_coba = (n_b * 3.0 + n_bc * 2.5 + n_c * 2.0) / mk_per_smt
                if round(ips_coba, 2) >= ips_butuh:
                    saran_nilai = "6 MK (18 SKS): minimal " + str(n_b) + " B, " + str(n_bc) + " BC, " + str(n_c) + " C (IPS = " + str(round(ips_coba, 2)) + ")"
                    ketemu = True
                n_bc = n_bc + 1
            n_b = n_b + 1
    else:
        ketemu = False
        n_a = 0
        while n_a <= mk_per_smt and ketemu == False:
            n_ab = 0
            while n_ab <= (mk_per_smt - n_a) and ketemu == False:
                n_b = mk_per_smt - n_a - n_ab
                ips_coba = (n_a * 4.0 + n_ab * 3.5 + n_b * 3.0) / mk_per_smt
                if round(ips_coba, 2) >= ips_butuh:
                    saran_nilai = "6 MK (18 SKS): minimal " + str(n_a) + " A, " + str(n_ab) + " AB, " + str(n_b) + " B (IPS = " + str(round(ips_coba, 2)) + ")"
                    ketemu = True
                n_ab = n_ab + 1
            n_a = n_a + 1

    print("------------------------------------------")
    print("Target:", nama_t, "(IPK >=", target_ipk, ", lulus <=", target_smt, "smt)")
    print("Sisa SKS:", sisa_sks, "SKS dalam", sisa_smt, "semester")
    print("Kuota SKS semester depan: Maks", kuota_sks, "SKS")
    print("IPK maksimal mungkin:", ipk_maks, "(kalau gak ulang MK lama)")
    print("IPS minimal dibutuhkan:", ips_butuh)
    print("Status target:", status_target)
    print("Kecukupan kuota SKS:", status_kuota)
    print("Contoh nilai per semester:", saran_nilai)
    print("Syarat lain Tel-U: EPrT daftar TA >= 450, TAK lulus, Tugas Akhir & Publikasi")

# ============================================================================
# Bagian 7: Cek Coba-coba Hasil Hitungan
# ============================================================================

# coba tes nilai pas di angka batas PAK Tel-U
nilai_tes = [85.01, 85.00, 75.00, 65.00, 60.00, 50.00, 40.00]
harus_dapat = ["A", "AB", "B", "BC", "C", "D", "E"]

jumlah_benar = 0
jumlah_salah = 0

print("--- Cek Batas Nilai PAK ---")
for i in range(len(nilai_tes)):
    x = nilai_tes[i]
    if x > 85:
        hasil = "A"
    elif x > 75:
        hasil = "AB"
    elif x > 65:
        hasil = "B"
    elif x > 60:
        hasil = "BC"
    elif x > 50:
        hasil = "C"
    elif x > 40:
        hasil = "D"
    else:
        hasil = "E"

    if hasil == harus_dapat[i]:
        jumlah_benar = jumlah_benar + 1
        print("NSM", x, "->", hasil, "(Sesuai)")
    else:
        jumlah_salah = jumlah_salah + 1
        print("NSM", x, "->", hasil, "(Salah, harusnya", harus_dapat[i], ")")

# cek ulang beberapa hasil hitungan di atas
print()
print("--- Cek Ringkasan Hasil Utama ---")
if ipk == 3.35:
    jumlah_benar = jumlah_benar + 1
    print("IPK = 3.35 -> Oke benar")
else:
    jumlah_salah = jumlah_salah + 1
    print("IPK masih salah:", ipk)

if sks_lulus == 54:
    jumlah_benar = jumlah_benar + 1
    print("SKS lulus = 54 -> Oke benar (UW1002 gak kehitung lulus)")
else:
    jumlah_salah = jumlah_salah + 1
    print("SKS lulus masih salah:", sks_lulus)

if kuota_sks == 24:
    jumlah_benar = jumlah_benar + 1
    print("Kuota SKS = 24 -> Oke benar")
else:
    jumlah_salah = jumlah_salah + 1
    print("Kuota SKS masih salah:", kuota_sks)

if median_nam == 3.5:
    jumlah_benar = jumlah_benar + 1
    print("Median NAM = 3.5 -> Oke benar")
else:
    jumlah_salah = jumlah_salah + 1
    print("Median masih salah:", median_nam)

if hasil_lulus_tkt[0] == False and hasil_lulus_tkt[1] == False:
    jumlah_benar = jumlah_benar + 1
    print("Status lulus Tingkat 1 & 2 = False -> Oke benar")
else:
    jumlah_salah = jumlah_salah + 1
    print("Status tingkat masih salah")

print()
print("Total pengecekan benar:", jumlah_benar, "| Salah:", jumlah_salah)

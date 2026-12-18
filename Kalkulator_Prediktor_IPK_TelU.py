# ============================================================================
# Tugas Besar Pengenalan Pemrograman: Kalkulator & Prediksi IPK Telkom University
# Versi Interaktif (Langsung Input Nilai + Menu Pilihan sesuai Skema.pdf)
# Berdasarkan Pedoman Akademik Universitas Telkom Tahun 2024
# (PU.022/AKD01/AKD-BPA/2024)
#
# Hanya memakai materi dasar Pengenalan Pemrograman:
# - Variabel, tipe data dasar, dan list sejajar
# - Operasi matematika & perbandingan
# - Percabangan if / elif / else
# - Perulangan for dan while (tanpa def / fungsi)
# ============================================================================

# Konstanta bobot Sub-CLO dan batas SKS Semester Antara
bobot_ujian = 0.125
bobot_quiz = 0.05
bobot_tugas = 0.075
maks_sks_antara = 9
syarat_eprt = [370, 410, 427, 450]

print("==========================================================")
print("   KALKULATOR & PREDIKTOR IPK TELKOM UNIVERSITY (PAK 2024)")
print("==========================================================")
print()

# ============================================================================
# TAHAP 1: INPUT PARAMETER AKADEMIK & NILAI MATA KULIAH
# ============================================================================
print("--- INPUT DATA AKADEMIK ---")
jenjang = input("Jenjang (S1 / D3 / D4 / S2 / S3): ").strip().upper()
semester_selesai = int(input("Jumlah semester yang sudah selesai (misal 3): "))
target_sks = int(input("Target total SKS lulus (misal 144 untuk S1): "))
nilai_eprt = int(input("Skor EPrT saat ini (misal 405): "))
tak_input = input("Apakah TAK Tingkat 1 sudah lulus? (y/n): ").strip().lower()
if tak_input == "y":
    tak_lulus = True
else:
    tak_lulus = False

lulus_tingkat = [False, False, False, False]

# List sejajar untuk menyimpan riwayat nilai mata kuliah
nama_mk = []
semester_mk = []
tingkat_mk = []
sks_mk = []
kategori_mk = []
jenis_mk = []
nsm_mk = []
huruf_mk = []

print()
print("--- INPUT NILAI MATA KULIAH ---")
banyak_data = int(input("Berapa jumlah riwayat nilai mata kuliah yang mau diinput? "))

for i in range(banyak_data):
    print()
    print("Mata Kuliah ke-" + str(i + 1) + ":")
    nm = input("  Nama MK (jika ulang, samakan namanya): ").strip()
    smt = int(input("  Diambil di semester ke-: "))
    tkt = int(input("  Tingkat MK (1 / 2 / 3 / 4): "))
    sks = int(input("  Jumlah SKS (misal 2, 3, 4): "))
    kat = input("  Kategori MK (MKWP / MKWK / IBPK / MKWU): ").strip().upper()
    pakai_subclo = input("  Input nilai dari 4 Sub-CLO? (y/n): ").strip().lower()

    if pakai_subclo == "y":
        nsm_hitung = 0.0
        for s_idx in range(4):
            print("    -- Sub-CLO", s_idx + 1, "--")
            u = float(input("      Nilai Ujian (0-100): "))
            while u < 0 or u > 100:
                print("      Nilai harus 0 sampai 100!")
                u = float(input("      Nilai Ujian (0-100): "))
            q = float(input("      Nilai Quiz (0-100): "))
            while q < 0 or q > 100:
                print("      Nilai harus 0 sampai 100!")
                q = float(input("      Nilai Quiz (0-100): "))
            t = float(input("      Nilai Tugas (0-100): "))
            while t < 0 or t > 100:
                print("      Nilai harus 0 sampai 100!")
                t = float(input("      Nilai Tugas (0-100): "))
            nsm_hitung = nsm_hitung + (u * bobot_ujian) + (q * bobot_quiz) + (t * bobot_tugas)
        nsm_val = round(nsm_hitung, 2)
        hrf_val = ""
    else:
        nsm_val = -1.0
        hrf_val = input("  Nilai Huruf (A / AB / B / BC / C / D / E): ").strip().upper()

    nama_mk.append(nm)
    semester_mk.append(smt)
    tingkat_mk.append(tkt)
    sks_mk.append(sks)
    kategori_mk.append(kat)
    jenis_mk.append("INDEKS_PRESTASI")
    nsm_mk.append(nsm_val)
    huruf_mk.append(hrf_val)

# ============================================================================
# PROSES HITUNG DASAR (KONVERSI PAK, NILAI TERAKHIR, IPS, IPT, IPK, KUOTA SKS)
# ============================================================================
angka_mk = []
lulus_mk = []

for i in range(banyak_data):
    nsm = nsm_mk[i]
    huruf = huruf_mk[i]
    angka = 0.0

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

    tkt = tingkat_mk[i]
    kat = kategori_mk[i]
    lulus = False
    if jenjang == "S1":
        if tkt == 4 or kat == "MKWK" or kat == "IBPK":
            if angka >= 2.0:
                lulus = True
        else:
            if angka >= 1.0:
                lulus = True
    elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
        if angka >= 2.0:
            lulus = True
    elif jenjang == "S3":
        if angka >= 3.0:
            lulus = True

    angka_mk.append(angka)
    lulus_mk.append(lulus)

# Saring nilai pengambilan terakhir jika ada MK yang diulang (Pasal 40 ayat 17)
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
    ketemu = False
    posisi = -1
    j = 0
    while j < len(nama_unik) and ketemu == False:
        if nama_unik[j].lower() == nama_mk[i].lower():
            ketemu = True
            posisi = j
        j = j + 1

    if ketemu == False:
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

banyak_mk_unik = len(nama_unik)

# Hitung IPS tiap semester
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

# Hitung IPT per tingkat (Tingkat 1 sampai 4)
daftar_ipt = []
daftar_sks_tkt = []
for tkt in range(1, 5):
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

# Evaluasi status lulus tiap tingkat sejak awal agar konsisten di semua menu
for tkt in range(1, 5):
    jumlah_mk_tkt = 0
    banyak_belum_lulus = 0
    for i in range(banyak_mk_unik):
        if tingkat_unik[i] == tkt:
            jumlah_mk_tkt = jumlah_mk_tkt + 1
            if lulus_unik[i] == False:
                banyak_belum_lulus = banyak_belum_lulus + 1
    mk_ok = (banyak_belum_lulus == 0 and jumlah_mk_tkt > 0)
    ipt_ok = (daftar_ipt[tkt - 1] >= 2.0)
    eprt_ok = (nilai_eprt >= syarat_eprt[tkt - 1])
    if tkt == 1:
        tak_ok = tak_lulus
    else:
        tak_ok = True
    lulus_tingkat[tkt - 1] = (mk_ok and ipt_ok and eprt_ok and tak_ok)

# Hitung IPK (hanya MK lulus dan nilai terakhir)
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

# Hitung kuota SKS semester depan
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

# ============================================================================
# TAHAP 2: MENU PILIHAN INTERAKTIF (SESUAI SKEMA.PDF)
# ============================================================================
jalan = True
while jalan == True:
    print()
    print("==========================================================")
    print("MENU PILIHAN (Jenjang:", jenjang, "| IPK:", ipk, "| SKS Lulus:", sks_lulus, ")")
    print("==========================================================")
    print("1. KALKULATOR (NSM, NMK/NAM, IPS, IPT, IPK, Kuota SKS & Statistika)")
    print("2. PREDIKSI   (Sisa Sub-CLO, Simulasi Semester, Simulasi Ulang MK)")
    print("3. EVALUASI   (Kelulusan Tingkat, Surat Peringatan, Prioritas MK)")
    print("4. PERENCANA  (Target IPK, Predikat Kelulusan, Kombinasi Nilai)")
    print("0. KELUAR")
    pilih = input("Pilih menu (0-4): ").strip()

    # ------------------------------------------------------------------------
    # MODUL 1: KALKULATOR & STATISTIKA DASAR
    # ------------------------------------------------------------------------
    if pilih == "1":
        print()
        print("--- Daftar Mata Kuliah (Nilai Terakhir) ---")
        for i in range(banyak_mk_unik):
            print(" ", nama_unik[i], "| Smt", semester_unik[i],
                  "| Tkt", tingkat_unik[i], "|", sks_unik[i], "SKS |",
                  huruf_unik[i], "(" + str(angka_unik[i]) + ") | Lulus:", lulus_unik[i])

        print()
        print("--- IPS per Semester ---")
        for smt in range(1, semester_selesai + 1):
            print("  Semester", smt, ": IPS =", daftar_ips[smt - 1], "(Total", daftar_sks_smt[smt - 1], "SKS)")

        print()
        print("--- IPT per Tingkat ---")
        for tkt in range(1, 5):
            if daftar_sks_tkt[tkt - 1] > 0:
                print("  Tingkat", tkt, ": IPT =", daftar_ipt[tkt - 1], "(Total", daftar_sks_tkt[tkt - 1], "SKS)")

        print()
        print("--- Ringkasan IPK & Kuota SKS ---")
        print("  IPK sekarang    :", ipk)
        print("  Total SKS lulus :", sks_lulus, "dari", target_sks, "SKS")
        print("  Total nilai mutu:", round(total_mutu_ipk, 2))
        print("  Jumlah MK lulus :", jumlah_mk_lulus, "dari", banyak_mk_unik, "MK")
        print("  Kuota SKS Smt", semester_depan, ": Maksimal", kuota_sks, "SKS (IPS terakhir =", ips_terakhir, ")")

        if banyak_mk_unik > 0:
            daftar_huruf = ["A", "AB", "B", "BC", "C", "D", "E"]
            jumlah_huruf = [0, 0, 0, 0, 0, 0, 0]
            for i in range(banyak_mk_unik):
                for k in range(len(daftar_huruf)):
                    if huruf_unik[i] == daftar_huruf[k]:
                        jumlah_huruf[k] = jumlah_huruf[k] + 1

            print()
            print("--- Statistika Dasar Nilai ---")
            for k in range(len(daftar_huruf)):
                persen = round((jumlah_huruf[k] / banyak_mk_unik) * 100, 1)
                batang = ""
                for b in range(jumlah_huruf[k]):
                    batang = batang + "#"
                print("  Nilai", daftar_huruf[k], ":", jumlah_huruf[k], "MK (", persen, "%) |", batang)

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

            total_angka = 0.0
            nilai_min = angka_unik[0]
            nilai_max = angka_unik[0]
            angka_urut = []
            for i in range(banyak_mk_unik):
                n = angka_unik[i]
                total_angka = total_angka + n
                angka_urut.append(n)
                if n < nilai_min:
                    nilai_min = n
                if n > nilai_max:
                    nilai_max = n

            rata_rata_nam = total_angka / banyak_mk_unik
            range_nam = nilai_max - nilai_min

            masih_tukar = True
            batas = len(angka_urut) - 1
            while masih_tukar == True and batas >= 1:
                masih_tukar = False
                for i in range(batas):
                    if angka_urut[i] > angka_urut[i + 1]:
                        tmp = angka_urut[i]
                        angka_urut[i] = angka_urut[i + 1]
                        angka_urut[i + 1] = tmp
                        masih_tukar = True
                batas = batas - 1

            tengah = banyak_mk_unik // 2
            if banyak_mk_unik % 2 == 1:
                median_nam = angka_urut[tengah]
            else:
                median_nam = (angka_urut[tengah - 1] + angka_urut[tengah]) / 2

            jumlah_kuadrat = 0.0
            for i in range(banyak_mk_unik):
                selisih = angka_unik[i] - rata_rata_nam
                jumlah_kuadrat = jumlah_kuadrat + (selisih * selisih)
            variansi_nam = jumlah_kuadrat / banyak_mk_unik
            std_dev_nam = variansi_nam ** 0.5

            print("  Rata-rata NAM:", round(rata_rata_nam, 2), "| Median:", round(median_nam, 2), "| Modus:", modus)
            print("  Min:", nilai_min, "| Max:", nilai_max, "| Range:", range_nam, "| Std Dev:", round(std_dev_nam, 2))

        if len(daftar_ips) > 0:
            banyak_smt = len(daftar_ips)
            total_x = 0.0
            total_y = 0.0
            for i in range(banyak_smt):
                total_x = total_x + (i + 1)
                total_y = total_y + daftar_ips[i]
            rata_x = total_x / banyak_smt
            rata_y = total_y / banyak_smt

            bagian_atas = 0.0
            bagian_bawah = 0.0
            for i in range(banyak_smt):
                bagian_atas = bagian_atas + (((i + 1) - rata_x) * (daftar_ips[i] - rata_y))
                bagian_bawah = bagian_bawah + (((i + 1) - rata_x) * ((i + 1) - rata_x))
            if bagian_bawah > 0:
                kemiringan = bagian_atas / bagian_bawah
            else:
                kemiringan = 0.0
            konstanta = rata_y - (kemiringan * rata_x)
            prediksi_ips = konstanta + (kemiringan * (semester_selesai + 1))
            if prediksi_ips > 4.0:
                prediksi_ips = 4.0
            elif prediksi_ips < 0.0:
                prediksi_ips = 0.0
            print("  Tren IPS: IPS =", round(konstanta, 2), "+", round(kemiringan, 2), "* Semester | Perkiraan IPS Smt", semester_depan, "=", round(prediksi_ips, 2))

    # ------------------------------------------------------------------------
    # MODUL 2: PREDIKSI (SISA SUB-CLO, SIMULASI SEMESTER, SIMULASI ULANG MK)
    # ------------------------------------------------------------------------
    elif pilih == "2":
        print()
        print("--- SUB-MENU PREDIKSI ---")
        print("  a. Prediksi nilai minimal sisa Sub-CLO")
        print("  b. Simulasi rencana Semester Baru / Semester Antara")
        print("  c. Simulasi mengulang mata kuliah")
        sub = input("Pilih (a/b/c): ").strip().lower()

        if sub == "a":
            n_sudah = int(input("Berapa Sub-CLO yang sudah selesai? (1-3): "))
            skor_sudah = 0.0
            bobot_sudah = 0.0
            for i in range(n_sudah):
                print("  Sub-CLO", i + 1)
                u = float(input("    Nilai Ujian (0-100): "))
                q = float(input("    Nilai Quiz (0-100): "))
                t = float(input("    Nilai Tugas (0-100): "))
                skor_sudah = skor_sudah + (u * bobot_ujian) + (q * bobot_quiz) + (t * bobot_tugas)
                bobot_sudah = bobot_sudah + bobot_ujian + bobot_quiz + bobot_tugas

            sisa_bobot = round(1.0 - bobot_sudah, 4)
            target_huruf = ["A", "AB", "B", "BC", "C"]
            batas_nilai = [85.0, 75.0, 65.0, 60.0, 50.0]

            print()
            for i in range(len(target_huruf)):
                minimal_nsm = batas_nilai[i] + 0.01
                if sisa_bobot <= 0:
                    rata_butuh = 0.0
                    if skor_sudah >= minimal_nsm:
                        ket = "Target sudah tercapai"
                    else:
                        ket = "Tidak tercapai"
                else:
                    rata_butuh = (minimal_nsm - skor_sudah) / sisa_bobot
                    if rata_butuh <= 0:
                        rata_butuh = 0.0
                        ket = "Sudah pasti tercapai"
                    elif rata_butuh > 100:
                        ket = "Tidak mungkin tercapai (butuh > 100)"
                    elif rata_butuh > 85:
                        ket = "Sangat menantang"
                    elif rata_butuh > 70:
                        ket = "Realistis"
                    else:
                        ket = "Aman / mudah dicapai"
                print("  Target", target_huruf[i], "| Terkumpul:", round(skor_sudah, 2),
                      "| Sisa butuh rata-rata >=", round(rata_butuh, 2), "->", ket)

        elif sub == "b":
            jenis_smt = input("Semester Reguler atau Semester Antara? (r/a): ").strip().lower()
            if jenis_smt == "a":
                batas_sks = maks_sks_antara
                label_smt = "Semester Antara"
            else:
                batas_sks = kuota_sks
                label_smt = "Semester Reguler"

            n_ren = int(input("Berapa jumlah MK yang direncanakan? "))
            total_sks_ren = 0
            total_mutu_ren = 0.0
            sks_lulus_ren = 0
            mutu_lulus_ren = 0.0

            for i in range(n_ren):
                s = int(input("  SKS MK ke-" + str(i + 1) + ": "))
                h = input("  Perkiraan huruf MK ke-" + str(i + 1) + " (A/AB/B/BC/C/D/E): ").strip().upper()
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

            print()
            if total_sks_ren > batas_sks:
                print("[" + label_smt + "] DITOLAK! Total", total_sks_ren, "SKS melebihi batas", batas_sks, "SKS")
            else:
                ips_ren = round(total_mutu_ren / total_sks_ren, 2)
                mutu_lama = ipk * sks_lulus
                ipk_baru = round((mutu_lama + mutu_lulus_ren) / (sks_lulus + sks_lulus_ren), 2)
                selisih_ipk = round(ipk_baru - ipk, 2)
                print("[" + label_smt + "] BOLEH DIAMBIL (" + str(total_sks_ren) + "/" + str(batas_sks) + " SKS)")
                print("  Perkiraan IPS:", ips_ren)
                print("  Perkiraan IPK:", ipk, "->", ipk_baru, "(selisih:", selisih_ipk, ")")

        elif sub == "c":
            nama_dicari = input("Masukkan nama MK yang ingin diulang: ").strip()
            huruf_baru = input("Target nilai huruf baru (A/AB/B/BC/C/D/E): ").strip().upper()

            ketemu = False
            pos = -1
            p = 0
            while p < banyak_mk_unik and ketemu == False:
                if nama_unik[p].lower() == nama_dicari.lower():
                    ketemu = True
                    pos = p
                p = p + 1

            print()
            if ketemu == False:
                print("Mata kuliah", nama_dicari, "tidak ditemukan di riwayat.")
            else:
                tkt_mk = tingkat_unik[pos]
                if lulus_unik[pos] == True and lulus_tingkat[tkt_mk - 1] == True:
                    print("DITOLAK (Pasal 40 ayat 18):", nama_unik[pos], "sudah lulus dan Tingkat", tkt_mk, "juga sudah lulus.")
                else:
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

                    lulus_baru = False
                    if jenjang == "S1":
                        if tkt_mk == 4 or kategori_unik[pos] == "MKWK" or kategori_unik[pos] == "IBPK":
                            lulus_baru = (angka_baru >= 2.0)
                        else:
                            lulus_baru = (angka_baru >= 1.0)
                    elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
                        lulus_baru = (angka_baru >= 2.0)
                    elif jenjang == "S3":
                        lulus_baru = (angka_baru >= 3.0)

                    sks_nya = sks_unik[pos]
                    angka_lama = angka_unik[pos]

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

                    if sks_baru > 0:
                        ipk_hasil = round(mutu_baru / sks_baru, 2)
                    else:
                        ipk_hasil = 0.0
                    selisih = round(ipk_hasil - ipk, 2)

                    print("Simulasi Ulang:", nama_unik[pos], "(" + huruf_unik[pos], "->", huruf_baru + ")")
                    print("  IPK:", ipk, "->", ipk_hasil, "(selisih:", selisih, ")")
                    if angka_baru < angka_lama:
                        print("  Peringatan: Nilai terakhir yang dipakai (Pasal 40 ayat 17), IPK jadi turun!")
                    elif angka_baru == angka_lama:
                        print("  Info: Nilai sama, IPK tetap.")
                    else:
                        print("  Bagus: Mengulang MK ini menaikkan IPK.")
        else:
            print("Pilihan sub-menu tidak dikenal.")

    # ------------------------------------------------------------------------
    # MODUL 3: EVALUASI (KELULUSAN TINGKAT, SP, PRIORITAS PERBAIKAN MK)
    # ------------------------------------------------------------------------
    elif pilih == "3":
        print()
        print("--- 1. Evaluasi Kelulusan Tingkat ---")
        for tkt in range(1, 5):
            if daftar_sks_tkt[tkt - 1] > 0:
                daftar_belum_lulus = ""
                for i in range(banyak_mk_unik):
                    if tingkat_unik[i] == tkt and lulus_unik[i] == False:
                        teks = nama_unik[i] + " (" + huruf_unik[i] + ")"
                        if daftar_belum_lulus == "":
                            daftar_belum_lulus = teks
                        else:
                            daftar_belum_lulus = daftar_belum_lulus + ", " + teks

                print("  Tingkat", tkt, "| IPT:", daftar_ipt[tkt - 1], "| EPrT:", nilai_eprt, "/", syarat_eprt[tkt - 1], "| Lulus:", lulus_tingkat[tkt - 1])
                if lulus_tingkat[tkt - 1] == False:
                    if daftar_belum_lulus != "":
                        print("    - MK belum lulus:", daftar_belum_lulus)
                    if daftar_ipt[tkt - 1] < 2.0:
                        print("    - IPT kurang dari 2.00")
                    if nilai_eprt < syarat_eprt[tkt - 1]:
                        print("    - EPrT kurang dari batas minimal (", syarat_eprt[tkt - 1], ")")
                    if tkt == 1 and tak_lulus == False:
                        print("    - Syarat TAK Tingkat 1 belum lulus")

        print()
        print("--- 2. Deteksi Surat Peringatan (Awal Semester", semester_depan, ") ---")
        s = semester_depan
        t1 = lulus_tingkat[0]
        if jenjang == "S1" or jenjang == "D4":
            if s > 12:
                status_sp = "SPA (Masa perpanjangan - harus sidang akademik UPPS)"
            elif s == 12:
                status_sp = "SP-3 Masa Studi Tambahan"
            elif s == 11:
                status_sp = "SP-2 Masa Studi Tambahan"
            elif s == 10:
                status_sp = "SP-1 Masa Studi Tambahan"
            elif s >= 8 and (t1 == False or sks_lulus < 80 or ipk < 2.0):
                status_sp = "SPA Masa Studi Normal (cek Tkt 1, SKS >= 80, IPK >= 2.00)"
            elif s == 5 and (t1 == False or ipk < 2.0):
                status_sp = "SP-3 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif s == 4 and (t1 == False or ipk < 2.0):
                status_sp = "SP-2 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif s == 3 and (t1 == False or ipk < 2.0):
                status_sp = "SP-1 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif ipk < 2.0:
                status_sp = "Waspada (IPK di bawah 2.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"
        elif jenjang == "D3":
            if s > 8:
                status_sp = "SPA (Masa perpanjangan D3)"
            elif s == 8:
                status_sp = "SP-1 Masa Studi Tambahan D3"
            elif s >= 6 and (t1 == False or ipk < 2.0):
                status_sp = "SPA Masa Studi Normal D3"
            elif s == 5 and (t1 == False or ipk < 2.0):
                status_sp = "SP-3 Masa Studi Normal D3"
            elif s == 4 and (t1 == False or ipk < 2.0):
                status_sp = "SP-2 Masa Studi Normal D3"
            elif s == 3 and (t1 == False or ipk < 2.0):
                status_sp = "SP-1 Masa Studi Normal D3"
            elif ipk < 2.0:
                status_sp = "Waspada (IPK di bawah 2.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"
        else:
            if ipk < 3.0:
                status_sp = "Waspada (IPK S2/S3 di bawah 3.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"
        print("  Status:", status_sp)

        print()
        print("--- 3. Daftar Prioritas Perbaikan MK ---")
        wajib_ulang = []
        saran_ulang = []
        tambah_mutu = []
        for i in range(banyak_mk_unik):
            if jenis_unik[i] == "INDEKS_PRESTASI":
                if lulus_unik[i] == False:
                    wajib_ulang.append(i)
                else:
                    tkt_nya = tingkat_unik[i]
                    if angka_unik[i] < 3.0 and lulus_tingkat[tkt_nya - 1] == False:
                        saran_ulang.append(i)
                        tambah_mutu.append(round(sks_unik[i] * (4.0 - angka_unik[i]), 2))

        masih_tukar = True
        batas = len(tambah_mutu) - 1
        while masih_tukar == True and batas >= 1:
            masih_tukar = False
            for i in range(batas):
                if tambah_mutu[i] < tambah_mutu[i + 1]:
                    tmp = tambah_mutu[i]
                    tambah_mutu[i] = tambah_mutu[i + 1]
                    tambah_mutu[i + 1] = tmp
                    tmp2 = saran_ulang[i]
                    saran_ulang[i] = saran_ulang[i + 1]
                    saran_ulang[i + 1] = tmp2
                    masih_tukar = True
            batas = batas - 1

        print("  Prioritas 1 (Wajib Ulang):")
        if len(wajib_ulang) == 0:
            print("    - Tidak ada (semua MK sudah lulus)")
        else:
            for k in range(len(wajib_ulang)):
                idx = wajib_ulang[k]
                print("    *", nama_unik[idx], "(" + str(sks_unik[idx]), "SKS) | Nilai:", huruf_unik[idx])

        print("  Prioritas 2 (Saran Ulang untuk Naikkan IPK):")
        if len(saran_ulang) == 0:
            print("    - Tidak ada saran perbaikan MK")
        else:
            for k in range(len(saran_ulang)):
                idx = saran_ulang[k]
                print("    *", nama_unik[idx], "(Tkt", tingkat_unik[idx], ",", sks_unik[idx], "SKS) | Nilai:", huruf_unik[idx], "| Jika jadi A: +" + str(tambah_mutu[k]), "mutu")

    # ------------------------------------------------------------------------
    # MODUL 4: PERENCANA (TARGET IPK, PREDIKAT, KOMBINASI NILAI)
    # ------------------------------------------------------------------------
    elif pilih == "4":
        print()
        print("--- PERENCANA TARGET IPK & PREDIKAT ---")
        target_ipk = float(input("Target IPK saat lulus (misal 3.51 untuk Cumlaude): "))
        target_smt = int(input("Target lulus di semester ke- (misal 8 untuk S1): "))
        syarat_in = input("Apakah syarat tambahan predikat (EPrT, TAK, TA/publikasi) terpenuhi? (y/n): ").strip().lower()
        syarat_ok = (syarat_in == "y")

        # Evaluasi predikat untuk target IPK tersebut
        if jenjang == "S1" or jenjang == "D4" or jenjang == "D3":
            if jenjang == "D3":
                batas_normal = 6
            else:
                batas_normal = 8
            if target_ipk < 2.0:
                predikat = "Belum memenuhi syarat lulus (IPK < 2.00)"
            elif target_ipk >= 3.91 and target_smt <= batas_normal:
                if syarat_ok == True:
                    predikat = "Sempurna (Summa Cumlaude)"
                else:
                    predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat sesuai Pasal 7 ayat 4"
            elif target_ipk >= 3.51 and target_smt <= batas_normal:
                if syarat_ok == True:
                    predikat = "Dengan Pujian (Cumlaude)"
                else:
                    predikat = "Sangat Memuaskan - turun 1 tingkat sesuai Pasal 7 ayat 4"
            elif target_ipk >= 3.01:
                predikat = "Sangat Memuaskan"
            elif target_ipk >= 2.76:
                predikat = "Memuaskan"
            else:
                predikat = "Lulus (IPK 2.00 - 2.75)"
        else:
            if target_ipk < 3.0:
                predikat = "Belum memenuhi syarat lulus (IPK < 3.00)"
            elif target_ipk >= 3.96 and ((jenjang == "S2" and target_smt <= 4) or (jenjang == "S3" and target_smt <= 6)):
                if syarat_ok == True:
                    predikat = "Sempurna (Summa Cumlaude)"
                else:
                    predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat sesuai Pasal 7 ayat 4"
            elif target_ipk >= 3.76 and ((jenjang == "S2" and target_smt <= 4) or (jenjang == "S3" and target_smt <= 8)):
                if syarat_ok == True:
                    predikat = "Dengan Pujian (Cumlaude)"
                else:
                    predikat = "Sangat Memuaskan - turun 1 tingkat sesuai Pasal 7 ayat 4"
            elif target_ipk >= 3.51:
                predikat = "Sangat Memuaskan"
            elif target_ipk >= 3.26:
                predikat = "Memuaskan"
            else:
                predikat = "Lulus (IPK 3.00 - 3.25)"

        sisa_sks = target_sks - sks_lulus
        mutu_sekarang = ipk * sks_lulus
        sisa_smt = target_smt - semester_selesai
        mk_per_smt = 6

        print()
        print("  Perkiraan Predikat jika target tercapai:", predikat)
        if sisa_sks <= 0:
            print("  Sisa SKS sudah 0 (target SKS sudah terpenuhi).")
        else:
            ipk_maks = round((mutu_sekarang + (4.0 * sisa_sks)) / target_sks, 2)
            mutu_butuh = (target_ipk * target_sks) - mutu_sekarang
            ips_butuh = round(mutu_butuh / sisa_sks, 2)

            if ips_butuh > 4.0:
                status_target = "Tidak mungkin cuma dari sisa SKS (harus ulang MK lama atau turunkan target)"
            elif ips_butuh > 3.75:
                status_target = "Sangat menantang (hampir semua matkul harus A)"
            elif ips_butuh > 3.50:
                status_target = "Menantang (harus konsisten A dan AB)"
            elif ips_butuh > 3.00:
                status_target = "Realistis (mayoritas AB dan B, jaga IPS > 3.00)"
            elif ips_butuh > 0:
                status_target = "Sangat realistis / aman"
            else:
                ips_butuh = 0.0
                status_target = "Target sudah tercapai!"

            if sisa_smt <= 0:
                status_kuota = "Target semester sudah terlewati"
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
                    status_kuota = "Cukup (rata-rata " + str(rata_sks) + " SKS/smt, kapasitas " + str(total_kapasitas) + " SKS)"
                else:
                    status_kuota = "Kurang " + str(sisa_sks - total_kapasitas) + " SKS (ambil Semester Antara)"

            saran_nilai = ""
            if ips_butuh > 4.0:
                saran_nilai = "Tidak ada kombinasi yang bisa (butuh IPS > 4.00)"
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

            print("  Sisa SKS                :", sisa_sks, "SKS dalam", sisa_smt, "semester")
            print("  IPK maksimal mungkin    :", ipk_maks, "(tanpa ulang MK lama)")
            print("  IPS minimal dibutuhkan  :", ips_butuh)
            print("  Status target           :", status_target)
            print("  Kecukupan kuota SKS     :", status_kuota)
            print("  Contoh nilai/semester   :", saran_nilai)

    elif pilih == "0":
        jalan = False
        print("Terima kasih! Program selesai.")
    else:
        print("Pilihan tidak valid, silakan pilih 0 sampai 4.")

    if jalan == True:
        print()
        lanjut = input("Kembali ke menu utama? (y/n): ").strip().lower()
        if lanjut != "y":
            jalan = False
            print("Terima kasih! Program selesai.")

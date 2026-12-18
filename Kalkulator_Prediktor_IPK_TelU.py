# ============================================================================
# Tugas Besar Pengenalan Pemrograman: Kalkulator & Prediksi IPK Telkom University
# Menu Utama Langsung di Awal (Fokus: Persentase Kelulusan, Prediksi MK/Sub-CLO,
# Prediksi Semester/IPS, dan Prediksi IPK)
# Berdasarkan Pedoman Akademik Universitas Telkom Tahun 2024
# (PU.022/AKD01/AKD-BPA/2024)
#
# Hanya memakai materi dasar Pengenalan Pemrograman:
# - Variabel, tipe data dasar, dan list
# - Operasi matematika & perbandingan
# - Percabangan if / elif / else
# - Perulangan for dan while (tanpa def / fungsi)
# ============================================================================

# Konstanta aturan Tel-U (PAK 2024)
bobot_ujian = 0.125
bobot_quiz = 0.05
bobot_tugas = 0.075
maks_sks_antara = 9
syarat_eprt = [370, 410, 427, 450]

print("=================================================================")
print("  KALKULATOR & PREDIKTOR KELULUSAN, IPS, DAN IPK TEL-U (PAK 2024)")
print("=================================================================")

jalan = True
while jalan == True:
    print()
    print("=================================================================")
    print("MENU UTAMA - Pilih yang ingin dihitung / diprediksi:")
    print("=================================================================")
    print("1. Prediksi Nilai per Mata Kuliah (Sub-CLO -> Target Lulus / A-C)")
    print("2. Prediksi Nilai per Semester    (IPS & Kuota SKS Semester Depan)")
    print("3. Prediksi IPK & Sisa Semester   (Strategi Target IPK & Predikat)")
    print("4. Cek Tingkat Persentase Kelulusan (MK, SKS, Tingkat, EPrT, SP)")
    print("0. Keluar")
    pilih = input("Pilih menu (0-4): ").strip()

    # ========================================================================
    # MENU 1: PREDIKSI NILAI PER MATA KULIAH (SUB-CLO)
    # ========================================================================
    if pilih == "1":
        print()
        print("--- MENU 1: PREDIKSI NILAI PER MATA KULIAH (SUB-CLO) ---")
        nama_mk = input("Nama Mata Kuliah: ").strip()
        jenjang = input("Jenjang (S1 / D3 / D4 / S2 / S3): ").strip().upper()
        kategori = input("Kategori MK (MKWP / MKWK / IBPK / MKWU): ").strip().upper()
        smt_mk = int(input("Diambil di semester ke-: "))

        # Deteksi tingkat otomatis dari semester
        tkt_mk = (smt_mk + 1) // 2
        if tkt_mk > 4:
            tkt_mk = 4

        # Tentukan batas minimal lulus MK sesuai aturan Tel-U
        if jenjang == "S1":
            if tkt_mk == 4 or kategori == "MKWK" or kategori == "IBPK":
                min_huruf_lulus = "C"
                min_nsm_lulus = 50.01
            else:
                min_huruf_lulus = "D"
                min_nsm_lulus = 40.01
        elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
            min_huruf_lulus = "C"
            min_nsm_lulus = 50.01
        else:
            min_huruf_lulus = "B"
            min_nsm_lulus = 65.01

        n_sudah = int(input("Berapa Sub-CLO yang sudah ada nilainya? (1-4): "))
        while n_sudah < 1 or n_sudah > 4:
            print("Masukkan angka 1 sampai 4!")
            n_sudah = int(input("Berapa Sub-CLO yang sudah ada nilainya? (1-4): "))

        skor_sudah = 0.0
        bobot_sudah = 0.0
        for s_idx in range(n_sudah):
            print("  -- Sub-CLO", s_idx + 1, "--")
            u = float(input("    Nilai Ujian (0-100): "))
            while u < 0 or u > 100:
                print("    Nilai harus 0 sampai 100!")
                u = float(input("    Nilai Ujian (0-100): "))
            q = float(input("    Nilai Quiz (0-100): "))
            while q < 0 or q > 100:
                print("    Nilai harus 0 sampai 100!")
                q = float(input("    Nilai Quiz (0-100): "))
            t = float(input("    Nilai Tugas (0-100): "))
            while t < 0 or t > 100:
                print("    Nilai harus 0 sampai 100!")
                t = float(input("    Nilai Tugas (0-100): "))

            skor_sudah = skor_sudah + (u * bobot_ujian) + (q * bobot_quiz) + (t * bobot_tugas)
            bobot_sudah = bobot_sudah + bobot_ujian + bobot_quiz + bobot_tugas

        skor_sudah = round(skor_sudah, 2)
        sisa_bobot = round(1.0 - bobot_sudah, 4)
        rata_sementara = round(skor_sudah / bobot_sudah, 2)

        # Persentase capaian terhadap batas minimal lulus MK
        persen_lulus_mk = round((skor_sudah / min_nsm_lulus) * 100, 1)
        if persen_lulus_mk > 100.0:
            persen_lulus_mk = 100.0

        print()
        print("Hasil untuk:", nama_mk, "(Tingkat", tkt_mk, "| Syarat lulus minimal:", min_huruf_lulus + ")")
        print("  Sub-CLO selesai     :", n_sudah, "dari 4 (", round(bobot_sudah * 100), "% bobot )")
        print("  Skor terkumpul      :", skor_sudah, "(Rata-rata sementara:", rata_sementara, ")")
        print("  Progres batas lulus :", persen_lulus_mk, "% menuju nilai minimal", min_huruf_lulus)

        if n_sudah == 4:
            if skor_sudah > 85:
                huruf = "A"
                angka = 4.0
            elif skor_sudah > 75:
                huruf = "AB"
                angka = 3.5
            elif skor_sudah > 65:
                huruf = "B"
                angka = 3.0
            elif skor_sudah > 60:
                huruf = "BC"
                angka = 2.5
            elif skor_sudah > 50:
                huruf = "C"
                angka = 2.0
            elif skor_sudah > 40:
                huruf = "D"
                angka = 1.0
            else:
                huruf = "E"
                angka = 0.0

            lulus_akhir = (skor_sudah >= min_nsm_lulus)
            print("  Nilai Akhir (NSM)   :", skor_sudah, "-> Huruf:", huruf, "(NAM:", angka, ")")
            if lulus_akhir == True:
                print("  Status Kelulusan    : LULUS")
            else:
                print("  Status Kelulusan    : TIDAK LULUS (wajib mengulang)")
        else:
            sisa_sub = 4 - n_sudah
            print()
            print("  Target yang harus dimaksimalkan di", sisa_sub, "Sub-CLO tersisa (Sub-CLO", str(n_sudah + 1) + "-4):")
            target_huruf = ["A", "AB", "B", "BC", "C", "D"]
            batas_nilai = [85.0, 75.0, 65.0, 60.0, 50.0, 40.0]

            for i in range(len(target_huruf)):
                minimal_nsm = batas_nilai[i] + 0.01
                rata_butuh = (minimal_nsm - skor_sudah) / sisa_bobot
                if rata_butuh <= 0:
                    rata_butuh = 0.0
                    ket = "Sudah pasti tercapai!"
                elif rata_butuh > 100:
                    ket = "Tidak mungkin tercapai (butuh > 100)"
                elif rata_butuh > 85:
                    ket = "Harus maksimal banget!"
                elif rata_butuh > 70:
                    ket = "Realistis, tetap fokus"
                else:
                    ket = "Aman / mudah dicapai"

                tanda_lulus = ""
                if target_huruf[i] == min_huruf_lulus:
                    tanda_lulus = " [BATAS LULUS]"

                print("    Target", target_huruf[i] + tanda_lulus, "-> butuh rata-rata >=", round(rata_butuh, 2), "->", ket)

    # ========================================================================
    # MENU 2: PREDIKSI NILAI PER SEMESTER (IPS & KUOTA SKS)
    # ========================================================================
    elif pilih == "2":
        print()
        print("--- MENU 2: PREDIKSI NILAI PER SEMESTER (IPS) ---")
        jenjang = input("Jenjang (S1 / D3 / D4 / S2 / S3): ").strip().upper()
        smt_sekarang = int(input("Ini semester ke berapa? (misal 1, 2, 3): "))
        target_ips = float(input("Target IPS yang ingin dicapai semester ini (misal 3.25): "))

        n_sudah_mk = int(input("Berapa MK di semester ini yang nilainya SUDAH keluar? (boleh 0): "))
        sks_sudah = 0
        mutu_sudah = 0.0
        mk_lulus_smt = 0

        tkt_smt = (smt_sekarang + 1) // 2
        if tkt_smt > 4:
            tkt_smt = 4

        for i in range(n_sudah_mk):
            print("  MK sudah keluar ke-" + str(i + 1) + ":")
            s = int(input("    Jumlah SKS: "))
            h = input("    Nilai Huruf (A/AB/B/BC/C/D/E): ").strip().upper()
            kat = input("    Kategori (MKWP/MKWK/IBPK/MKWU): ").strip().upper()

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

            sks_sudah = sks_sudah + s
            mutu_sudah = mutu_sudah + (s * na)

            if jenjang == "S1":
                if tkt_smt == 4 or kat == "MKWK" or kat == "IBPK":
                    if na >= 2.0:
                        mk_lulus_smt = mk_lulus_smt + 1
                else:
                    if na >= 1.0:
                        mk_lulus_smt = mk_lulus_smt + 1
            elif jenjang == "D3" or jenjang == "D4" or jenjang == "S2":
                if na >= 2.0:
                    mk_lulus_smt = mk_lulus_smt + 1
            elif jenjang == "S3":
                if na >= 3.0:
                    mk_lulus_smt = mk_lulus_smt + 1

        n_sisa_mk = int(input("Berapa MK tersisa di semester ini yang BELUM keluar nilainya? (boleh 0): "))
        sks_sisa_smt = 0
        for i in range(n_sisa_mk):
            s = int(input("  SKS MK tersisa ke-" + str(i + 1) + ": "))
            sks_sisa_smt = sks_sisa_smt + s

        total_sks_smt = sks_sudah + sks_sisa_smt
        print()
        if total_sks_smt == 0:
            print("Belum ada SKS yang diinput.")
        else:
            if sks_sudah > 0:
                ips_sementara = round(mutu_sudah / sks_sudah, 2)
                persen_lulus_smt = round((mk_lulus_smt / n_sudah_mk) * 100, 1)
                print("  IPS sementara (", sks_sudah, "SKS ) :", ips_sementara)
                print("  Persentase MK lulus sementara:", persen_lulus_smt, "% (", mk_lulus_smt, "/", n_sudah_mk, "MK )")

            if sks_sisa_smt == 0:
                ips_final = round(mutu_sudah / sks_sudah, 2)
                if jenjang == "D3" or jenjang == "S1" or jenjang == "D4":
                    if (smt_sekarang + 1) <= 2:
                        kuota_depan = 20
                    elif ips_final > 3.00:
                        kuota_depan = 24
                    else:
                        kuota_depan = 20
                else:
                    if ips_final > 3.50:
                        kuota_depan = 24
                    else:
                        kuota_depan = 20

                print("  IPS Akhir Semester", smt_sekarang, "       :", ips_final)
                print("  Kuota SKS Semester", smt_sekarang + 1, "       : Maksimal", kuota_depan, "SKS")
                if ips_final >= target_ips:
                    print("  Status Target IPS            : TERCAPAI!")
                else:
                    print("  Status Target IPS            : Belum tercapai (kurang", round(target_ips - ips_final, 2), ")")
            else:
                ips_maks_smt = round((mutu_sudah + (4.0 * sks_sisa_smt)) / total_sks_smt, 2)
                mutu_butuh_smt = (target_ips * total_sks_smt) - mutu_sudah
                nam_butuh = round(mutu_butuh_smt / sks_sisa_smt, 2)

                print("  Total SKS Semester", smt_sekarang, "       :", total_sks_smt, "SKS (sisa", sks_sisa_smt, "SKS )")
                print("  IPS maksimal yang mungkin    :", ips_maks_smt)

                if nam_butuh > 4.0:
                    print("  Minimal rata-rata NAM sisa   :", nam_butuh, "-> Tidak mungkin tembus target di semester ini (maksimal", ips_maks_smt, ")")
                elif nam_butuh <= 0:
                    print("  Minimal rata-rata NAM sisa   : 0.0 -> Target IPS sudah pasti tercapai!")
                else:
                    if nam_butuh > 3.5:
                        patokan = "mayoritas A (4.0)"
                    elif nam_butuh > 3.0:
                        patokan = "campuran A dan AB (3.5 - 4.0)"
                    elif nam_butuh > 2.5:
                        patokan = "minimal B (3.0) dan AB"
                    elif nam_butuh > 2.0:
                        patokan = "minimal BC (2.5) dan B"
                    else:
                        patokan = "minimal C (2.0)"
                    print("  Minimal rata-rata NAM sisa   :", nam_butuh, "-> maksimalkan sisa", n_sisa_mk, "MK dengan", patokan)

                if target_ips > 3.00 and (jenjang == "S1" or jenjang == "D3" or jenjang == "D4") and (smt_sekarang + 1) > 2:
                    print("  Catatan Kuota SKS            : Jika target tercapai (> 3.00), semester depan dapat 24 SKS!")

    # ========================================================================
    # MENU 3: PREDIKSI IPK & STRATEGI SISA SEMESTER
    # ========================================================================
    elif pilih == "3":
        print()
        print("--- MENU 3: PREDIKSI IPK & STRATEGI SISA SEMESTER ---")
        jenjang = input("Jenjang (S1 / D3 / D4 / S2 / S3): ").strip().upper()
        smt_selesai = int(input("Jumlah semester yang sudah selesai (0 jika belum ada): "))
        target_sks = int(input("Target total SKS lulus (misal 144 untuk S1): "))

        if smt_selesai == 0:
            ipk_sekarang = 0.0
            sks_lulus = 0
            ips_terakhir = 0.0
        else:
            ipk_sekarang = float(input("IPK saat ini (misal 3.10): "))
            sks_lulus = int(input("Total SKS yang sudah lulus saat ini (misal 20): "))
            ips_terakhir = float(input("IPS semester terakhir (untuk hitung kuota SKS): "))

        target_ipk = float(input("Target IPK lulus yang diinginkan (misal 3.51 untuk Cumlaude): "))
        target_smt = int(input("Target lulus di semester ke berapa? (misal 8 untuk S1): "))
        syarat_in = input("Apakah syarat tambahan predikat (EPrT, TAK, TA/publikasi) terpenuhi? (y/n): ").strip().lower()
        syarat_ok = (syarat_in == "y")

        # Hitung kuota SKS semester depan
        smt_depan = smt_selesai + 1
        if jenjang == "D3" or jenjang == "S1" or jenjang == "D4":
            if smt_depan <= 2:
                kuota_sks = 20
            elif ips_terakhir > 3.00:
                kuota_sks = 24
            else:
                kuota_sks = 20
        else:
            if ips_terakhir > 3.50:
                kuota_sks = 24
            else:
                kuota_sks = 20

        # Cek predikat untuk target IPK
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
                    predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat (Pasal 7 ayat 4)"
            elif target_ipk >= 3.51 and target_smt <= batas_normal:
                if syarat_ok == True:
                    predikat = "Dengan Pujian (Cumlaude)"
                else:
                    predikat = "Sangat Memuaskan - turun 1 tingkat (Pasal 7 ayat 4)"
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
                    predikat = "Dengan Pujian (Cumlaude) - turun 1 tingkat"
            elif target_ipk >= 3.76 and ((jenjang == "S2" and target_smt <= 4) or (jenjang == "S3" and target_smt <= 8)):
                if syarat_ok == True:
                    predikat = "Dengan Pujian (Cumlaude)"
                else:
                    predikat = "Sangat Memuaskan - turun 1 tingkat"
            elif target_ipk >= 3.51:
                predikat = "Sangat Memuaskan"
            elif target_ipk >= 3.26:
                predikat = "Memuaskan"
            else:
                predikat = "Lulus (IPK 3.00 - 3.25)"

        sisa_sks = target_sks - sks_lulus
        sisa_smt = target_smt - smt_selesai
        mutu_sekarang = ipk_sekarang * sks_lulus
        persen_sks = round((sks_lulus / target_sks) * 100, 1)

        print()
        print("--- HASIL PREDIKSI IPK & STRATEGI ---")
        print("  Progres SKS lulus       :", sks_lulus, "/", target_sks, "SKS (", persen_sks, "% )")
        print("  Predikat jika tercapai  :", predikat)

        if sisa_sks <= 0:
            print("  Target SKS sudah terpenuhi!")
        else:
            ipk_maks = round((mutu_sekarang + (4.0 * sisa_sks)) / target_sks, 2)
            mutu_butuh = (target_ipk * target_sks) - mutu_sekarang
            ips_butuh = round(mutu_butuh / sisa_sks, 2)

            if ips_butuh > 4.0:
                status_target = "Tidak mungkin cuma dari sisa SKS -> HARUS mengulang MK nilai rendah atau turunkan target"
            elif ips_butuh > 3.75:
                status_target = "Sangat menantang (hampir semua MK di sisa semester harus A)"
            elif ips_butuh > 3.50:
                status_target = "Menantang (harus konsisten A dan AB di sisa semester)"
            elif ips_butuh > 3.00:
                status_target = "Realistis (mayoritas AB dan B, jaga IPS > 3.00 agar dapat 24 SKS)"
            elif ips_butuh > 0:
                status_target = "Aman / sangat realistis"
            else:
                ips_butuh = 0.0
                status_target = "Target IPK sudah tercapai!"

            # Cari contoh kombinasi nilai paling ringan per semester (asumsi 6 MK @ 3 SKS)
            mk_per_smt = 6
            saran_nilai = ""
            if ips_butuh > 4.0:
                saran_nilai = "Tidak ada kombinasi dari sisa SKS saja (butuh IPS > 4.00)"
            elif ips_butuh <= 2.0:
                saran_nilai = "Minimal 6 MK dapat C (IPS = 2.0)"
            elif ips_butuh <= 3.0:
                ketemu = False
                n_b = 0
                while n_b <= mk_per_smt and ketemu == False:
                    n_bc = 0
                    while n_bc <= (mk_per_smt - n_b) and ketemu == False:
                        n_c = mk_per_smt - n_b - n_bc
                        ips_coba = (n_b * 3.0 + n_bc * 2.5 + n_c * 2.0) / mk_per_smt
                        if round(ips_coba, 2) >= ips_butuh:
                            saran_nilai = "Minimal " + str(n_b) + " B, " + str(n_bc) + " BC, " + str(n_c) + " C (IPS = " + str(round(ips_coba, 2)) + ")"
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
                            saran_nilai = "Minimal " + str(n_a) + " A, " + str(n_ab) + " AB, " + str(n_b) + " B (IPS = " + str(round(ips_coba, 2)) + ")"
                            ketemu = True
                        n_ab = n_ab + 1
                    n_a = n_a + 1

            print("  Sisa SKS & Waktu        :", sisa_sks, "SKS di Semester", str(smt_selesai + 1) + "-" + str(target_smt), "(", sisa_smt, "semester )")
            print("  IPK maksimal mungkin    :", ipk_maks, "(kalau sisa SKS dapat A semua tanpa ulang MK)")
            print("  Minimal IPS per semester:", ips_butuh)
            print("  Status Strategi         :", status_target)
            print("  Contoh target 6 MK/smt  :", saran_nilai)

            if sisa_smt > 0:
                rata_sks = round(sisa_sks / sisa_smt, 1)
                if ips_butuh > 3.0:
                    kuota_nanti = 24
                else:
                    kuota_nanti = 20
                total_kapasitas = kuota_sks + ((sisa_smt - 1) * kuota_nanti)
                if sisa_sks <= total_kapasitas:
                    print("  Kecukupan Kuota SKS     : Cukup (rata-rata", rata_sks, "SKS/smt, kapasitas", total_kapasitas, "SKS)")
                else:
                    print("  Kecukupan Kuota SKS     : Kurang", sisa_sks - total_kapasitas, "SKS (pertimbangkan Semester Antara maks", maks_sks_antara, "SKS)")

    # ========================================================================
    # MENU 4: CEK TINGKAT PERSENTASE KELULUSAN & EVALUASI (TINGKAT, EPrT, SP)
    # ========================================================================
    elif pilih == "4":
        print()
        print("--- MENU 4: CEK TINGKAT PERSENTASE KELULUSAN & EVALUASI ---")
        jenjang = input("Jenjang (S1 / D3 / D4 / S2 / S3): ").strip().upper()
        smt_selesai = int(input("Jumlah semester yang sudah selesai: "))
        tkt_cek = int(input("Tingkat yang ingin dicek kelulusannya (1 / 2 / 3 / 4): "))
        total_mk_tkt = int(input("Total MK di Tingkat " + str(tkt_cek) + ": "))
        lulus_mk_tkt = int(input("Berapa MK di Tingkat " + str(tkt_cek) + " yang SUDAH lulus? "))
        ipt_tkt = float(input("Nilai IPT Tingkat " + str(tkt_cek) + " saat ini: "))
        ipk_cek = float(input("Nilai IPK keseluruhan saat ini: "))
        sks_lulus_cek = int(input("Total SKS lulus keseluruhan saat ini: "))
        target_sks_cek = int(input("Target total SKS lulus (misal 144): "))
        eprt_cek = int(input("Skor EPrT saat ini: "))
        tak_in = input("Apakah TAK Tingkat 1 sudah lulus? (y/n): ").strip().lower()
        tak_ok_cek = (tak_in == "y")

        # Hitung persentase kelulusan
        if total_mk_tkt > 0:
            persen_mk = round((lulus_mk_tkt / total_mk_tkt) * 100, 1)
        else:
            persen_mk = 0.0
        persen_sks = round((sks_lulus_cek / target_sks_cek) * 100, 1)

        # Cek 4 syarat kelulusan tingkat
        mk_ok = (total_mk_tkt > 0 and lulus_mk_tkt == total_mk_tkt)
        ipt_ok = (ipt_tkt >= 2.0)
        eprt_ok = (eprt_cek >= syarat_eprt[tkt_cek - 1])

        syarat_terpenuhi = 0
        if mk_ok == True:
            syarat_terpenuhi = syarat_terpenuhi + 1
        if ipt_ok == True:
            syarat_terpenuhi = syarat_terpenuhi + 1
        if eprt_ok == True:
            syarat_terpenuhi = syarat_terpenuhi + 1

        if tkt_cek == 1:
            total_syarat = 4
            if tak_ok_cek == True:
                syarat_terpenuhi = syarat_terpenuhi + 1
            lulus_tkt = (mk_ok and ipt_ok and eprt_ok and tak_ok_cek)
        else:
            total_syarat = 3
            lulus_tkt = (mk_ok and ipt_ok and eprt_ok)

        persen_syarat = round((syarat_terpenuhi / total_syarat) * 100, 1)

        # Deteksi status Surat Peringatan (awal semester depan)
        s = smt_selesai + 1
        if tkt_cek == 1:
            t1_lulus = lulus_tkt
        else:
            t1_in = input("Apakah Tingkat 1 sudah lulus? (y/n): ").strip().lower()
            t1_lulus = (t1_in == "y")

        if jenjang == "S1" or jenjang == "D4":
            if s > 12:
                status_sp = "SPA (Masa perpanjangan - harus sidang akademik UPPS)"
            elif s == 12:
                status_sp = "SP-3 Masa Studi Tambahan"
            elif s == 11:
                status_sp = "SP-2 Masa Studi Tambahan"
            elif s == 10:
                status_sp = "SP-1 Masa Studi Tambahan"
            elif s >= 8 and (t1_lulus == False or sks_lulus_cek < 80 or ipk_cek < 2.0):
                status_sp = "SPA Masa Studi Normal (cek Tkt 1, SKS >= 80, IPK >= 2.00)"
            elif s == 5 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-3 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif s == 4 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-2 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif s == 3 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-1 Masa Studi Normal (belum lulus Tkt 1 atau IPK < 2.00)"
            elif ipk_cek < 2.0:
                status_sp = "Waspada (IPK di bawah 2.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"
        elif jenjang == "D3":
            if s > 8:
                status_sp = "SPA (Masa perpanjangan D3)"
            elif s == 8:
                status_sp = "SP-1 Masa Studi Tambahan D3"
            elif s >= 6 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SPA Masa Studi Normal D3"
            elif s == 5 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-3 Masa Studi Normal D3"
            elif s == 4 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-2 Masa Studi Normal D3"
            elif s == 3 and (t1_lulus == False or ipk_cek < 2.0):
                status_sp = "SP-1 Masa Studi Normal D3"
            elif ipk_cek < 2.0:
                status_sp = "Waspada (IPK di bawah 2.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"
        else:
            if ipk_cek < 3.0:
                status_sp = "Waspada (IPK S2/S3 di bawah 3.00)"
            else:
                status_sp = "Aman (tidak kena surat peringatan)"

        print()
        print("--- HASIL TINGKAT PERSENTASE KELULUSAN ---")
        print("  Persentase MK lulus Tkt", tkt_cek, "   :", persen_mk, "% (", lulus_mk_tkt, "/", total_mk_tkt, "MK )")
        print("  Persentase SKS menuju lulus :", persen_sks, "% (", sks_lulus_cek, "/", target_sks_cek, "SKS )")
        print("  Kesiapan lulus Tingkat", tkt_cek, "    :", persen_syarat, "% (", syarat_terpenuhi, "/", total_syarat, "syarat terpenuhi )")
        print("  Status Lulus Tingkat", tkt_cek, "      :", lulus_tkt)

        if lulus_tkt == False:
            print("  Yang masih harus diperbaiki :")
            if mk_ok == False:
                print("    - Masih ada", total_mk_tkt - lulus_mk_tkt, "MK yang belum lulus di Tingkat", tkt_cek)
            if ipt_ok == False:
                print("    - IPT masih di bawah 2.00 (sekarang:", ipt_tkt, ")")
            if eprt_ok == False:
                print("    - Skor EPrT masih kurang dari", syarat_eprt[tkt_cek - 1], "(sekarang:", eprt_cek, ")")
            if tkt_cek == 1 and tak_ok_cek == False:
                print("    - Syarat TAK Tingkat 1 belum lulus")

        print("  Deteksi SP (Awal Smt", s, ")     :", status_sp)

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

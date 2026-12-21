from pyswip import Prolog
prolog = Prolog()

prolog.assertz("lonjakan_pejalan_kaki")  # F01 – MAN (Dava)
prolog.assertz("ojol_berhenti_di_jalan")  # F02 – MAN (Dava)
prolog.assertz("parkir_liar")  # F03 – MAN (Dava)
prolog.assertz("sterilisasi_drop_off_vvip")       # F04 – METHOD (Giza)
prolog.assertz("kapasitas_ruas_jalan_terbatas")   # F05 – MACHINE (Giza)
prolog.assertz("pintu_masuk_jis_terbatas")        # F06 – MACHINE (Giza)
prolog.assertz("penyempitan_danau_sunter_barat")  # F07 - MACHINE (Jocelyn)
prolog.assertz("dominasi_kendaraan_pribadi_dan_ojol")  # F08 - MATERIAL (Jocelyn)
prolog.assertz("kantong_parkir_terbatas") # F09 - MATERIAL (Tania)
prolog.assertz("kedatangan_serentak") # F10 - ENVIRONMENT (Tania)

prolog.assertz("bottleneck_akses_stadion :- sterilisasi_drop_off_vvip, pintu_masuk_jis_terbatas") # R1 (Giza)
prolog.assertz("risiko_kepadatan_meningkat :- penyempitan_danau_sunter_barat, dominasi_kendaraan_pribadi_dan_ojol")  # R2 (Jocelyn)
prolog.assertz("kepadatan_akses :- kedatangan_serentak, kapasitas_ruas_jalan_terbatas") # R3 (Tania)

# Task04: Uji 3 Query Inferensi (Tania)
def cek_query(goal):
    try:
        return bool(list(prolog.query(goal)))
    except Exception:
        return False

print("Q1 (bottleneck_akses_stadion)  :", cek_query("bottleneck_akses_stadion"))
print("Q2 (risiko_kepadatan_meningkat):", cek_query("risiko_kepadatan_meningkat"))
print("Q3 (kepadatan_akses)           :", cek_query("kepadatan_akses"))
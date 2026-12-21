"""Modul 7 - Relasi dan inferensi akses JIS (kelompok)."""

from pyswip import Prolog


def tambah_fakta(prolog):
    # F01-F03 (Dava)
    prolog.assertz("lonjakan_pejalan_kaki(v06)")  # F01
    prolog.assertz("ojol_berhenti(v10, v09)")  # F02
    prolog.assertz("parkir_liar(ruas(v10, v09), kapasitas(awal(1600), baru(600)))")  # F03

    # F04-F06 (Giza)

    # F07-F08 (Jocelyn)
    prolog.assertz("penyempitan(ruas(v10, v09), skenario(event2))")  # F07
    prolog.assertz("dominasi_moda(v22, kendaraan_pribadi_dan_ojol)")  # F08

    # F09-F10 (Tania)
    prolog.assertz("kantong_parkir_terbatas(v03)")  # F09
    prolog.assertz("kedatangan_serentak(gerbang(v01), tujuan(v22), pemicu(gate_14_00))")  # F10

def tambah_aturan(prolog):
    # R1 (Jocelyn)
    prolog.assertz(
        "ruas_menyempit_aktif(S, X, Y) :- "
        "penyempitan(ruas(X, Y), skenario(S)), "
        "skenario(S, ruas(X, Y), kapasitas(awal(A), baru(B))), "
        "B < A, B > 0"
    )

    # R2 (Tania)
    prolog.assertz(
        "tekanan_akses_jis(S, X, Y) :- "
        "skenario(S, ruas(X, Y), kapasitas(awal(A), baru(B))), "
        "B < A, "
        "kedatangan_serentak(gerbang(_), tujuan(Y), _)"
    )
    
    # R3 (Dava)
    prolog.assertz(
        "gangguan_samping(S, X, Y) :- skenario(S, ruas(X, Y), kapasitas(awal(A), baru(B))), B < A, ojol_berhenti(X, Y), parkir_liar(ruas(X, Y), _)"
    )


def uji_r1(prolog):
    for nomor, (goal, prediksi) in enumerate(
        [
            ("ruas_menyempit_aktif(event2, v10, v09)", True),
            ("ruas_menyempit_aktif(event1, v06, v22)", False),
            ("ruas_menyempit_aktif(event1, v10, v09)", False),
        ],
        1,
    ):
        aktual = bool(list(prolog.query(goal)))
        print(f"Uji {nomor} | {goal} -> {aktual}")
        assert aktual == prediksi, f"Prediksi berbeda untuk {goal}"

    solusi = list(prolog.query("ruas_menyempit_aktif(S, X, Y)"))
    print("Uji 4 | ruas_menyempit_aktif(S, X, Y) ->", solusi)
    assert solusi == [{"S": "event2", "X": "v10", "Y": "v09"}]


def uji_r2(prolog):
    for nomor, (goal, prediksi) in enumerate(
        [
            ("tekanan_akses_jis(event1, v06, v22)", True),
            ("tekanan_akses_jis(event2, v10, v09)", False),
            ("tekanan_akses_jis(event2, v06, v22)", False),
        ],
        5,
    ):
        aktual = bool(list(prolog.query(goal)))
        print(f"Uji {nomor} | {goal} -> {aktual}")
        assert aktual == prediksi, f"Prediksi berbeda untuk {goal}"

    solusi = list(prolog.query("tekanan_akses_jis(S, X, Y)"))
    print("Uji 8 | tekanan_akses_jis(S, X, Y) ->", solusi)
    assert solusi == [{"S": "event1", "X": "v06", "Y": "v22"}]

    # Query mengambil nilai struktur kapasitas (termasuk kapasitas 0 pada event1)
    kapasitas_skenario = list(
        prolog.query("skenario(S, ruas(X, Y), kapasitas(awal(A), baru(B)))")
    )
    print("Query struktur kapasitas ->", kapasitas_skenario)
    assert kapasitas_skenario == [
        {"S": "event1", "X": "v06", "Y": "v22", "A": 1500, "B": 0},
        {"S": "event2", "X": "v10", "Y": "v09", "A": 1600, "B": 600},
    ]

    
def uji_r3(prolog):
    for nomor, (goal, prediksi) in enumerate(
        [
            ("gangguan_samping(event2, v10, v09)", True),
            ("gangguan_samping(event1, v06, v22)", False),
            ("gangguan_samping(event1, v10, v09)", False),
        ],
        1,
    ):
        aktual = bool(list(prolog.query(goal)))
        print(f"Uji {nomor} | {goal} -> {aktual}")
        assert aktual == prediksi, f"Prediksi berbeda untuk {goal}"

    solusi = list(prolog.query("gangguan_samping(S, X, Y)"))
    print("Uji 4 | gangguan_samping(S, X, Y) ->", solusi)
    assert solusi == [{"S": "event2", "X": "v10", "Y": "v09"}]

if __name__ == "__main__":
    prolog = Prolog()
    # Skenario bersama
    prolog.assertz("skenario(event1, ruas(v06, v22), kapasitas(awal(1500), baru(0)))")
    prolog.assertz("skenario(event2, ruas(v10, v09), kapasitas(awal(1600), baru(600)))")
    tambah_fakta(prolog)
    tambah_aturan(prolog)
    assert list(prolog.query("dominasi_moda(v22, Moda)")) == [
        {"Moda": "kendaraan_pribadi_dan_ojol"}
    ]
    uji_r1(prolog)
    print("F08 dan keempat uji R1 sesuai prediksi.")
    uji_r2(prolog)
    print("Keempat uji R2 dan query struktur kapasitas sesuai prediksi.")
    uji_r3(prolog)
    print("Keempat uji R3 sesuai prediksi.")
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).with_name("pipeline_io.png")

fig, ax = plt.subplots(figsize=(18, 10))
ax.set_xlim(0, 18)
ax.set_ylim(0, 10)
ax.axis("off")


def box(x, y, w, h, fc, ec, lw=1.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.18",
                                fc=fc, ec=ec, lw=lw))


def card_h(lines):
    return 0.9 + 0.25 * len(lines)


def card(x, ytop, w, title, lines, fc, ec, num=None):
    h = card_h(lines)
    y = ytop - h
    box(x, y, w, h, fc, ec)
    tx = x + 0.2
    if num:
        ax.text(x + 0.38, ytop - 0.36, num, ha="center", va="center", fontsize=12,
                fontweight="bold", color="white",
                bbox=dict(boxstyle="circle,pad=0.25", fc=ec, ec=ec))
        tx = x + 0.75
    ax.text(tx, ytop - 0.36, title, ha="left", va="center", fontsize=12.5,
            fontweight="bold", color="#111827")
    ax.text(x + 0.25, ytop - 0.68, "\n".join(lines), ha="left", va="top",
            fontsize=10.3, color="#1f2937", linespacing=1.15)
    return y - 0.2  # ytop untuk kartu berikutnya


def column(x, w, title, sub, color, light):
    box(x, 1.75, w, 7.35, light, color, lw=2.2)
    ax.text(x + w / 2, 8.72, title, ha="center", va="center", fontsize=17,
            fontweight="bold", color=color)
    ax.text(x + w / 2, 8.33, sub, ha="center", va="center", fontsize=10.5, color="#4b5563")


def arrow(x0, x1, y=5.4):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="-|>", lw=3.2, color="#374151", mutation_scale=28))


ax.text(9, 9.65, "Alur Sistem: Input → Proses → Output", ha="center", va="center",
        fontsize=21, fontweight="bold", color="#0f172a")
ax.text(9, 9.25, "Max-Flow akses kendaraan menuju JIS · Ford-Fulkerson (klasik) vs Dinic (lanjut)",
        ha="center", va="center", fontsize=12, color="#475569")

# ---------------- INPUT ----------------
column(0.3, 5.1, "INPUT", "bahan yang dimasukkan", "#1d4ed8", "#eff6ff")
y = 8.05
y = card(0.5, y, 4.7, "Kasus JIS (file .yml)", [
    "• 22 titik: persimpangan & pintu masuk",
    "• 29 ruas jalan, tiap ruas punya arah",
    "• Kapasitas tiap ruas (kendaraan/jam)",
    "• Awal: V01 Gerbang Utama → Tujuan: V22 JIS",
], "white", "#1d4ed8")
y = card(0.5, y, 4.7, "Skenario gangguan", [
    "• Event 1: akses drop-off V06→V22 ditutup",
    "   (kapasitas 1.500 → 0)",
    "• Event 2: Jl. Danau Sunter Barat menyempit",
    "   (kapasitas 1.600 → 600)",
], "white", "#1d4ed8")
y = card(0.5, y, 4.7, "Bentuk model", [
    "Graf berarah dengan bobot = kapasitas",
    "(jalan dua arah disederhanakan satu arah)",
], "white", "#1d4ed8")

# ---------------- PROSES ----------------
column(6.5, 5.5, "PROSES", "yang dikerjakan program Python", "#b45309", "#fffbeb")
y = 8.05
y = card(6.7, y, 5.1, "Baca kasus & bentuk graf", [
    "File .yml diubah menjadi graf di memori,",
    "lengkap dengan kapasitas tiap ruas.",
], "white", "#b45309", num="1")
y = card(6.7, y, 5.1, "Ford-Fulkerson (klasik)", [
    "Cari satu jalur yang masih muat dari V01 ke V22,",
    "kirim kendaraan sebanyak yang muat, ulangi",
    "sampai tidak ada jalur tersisa.",
], "white", "#b45309", num="2")
y = card(6.7, y, 5.1, "Dinic (lanjut)", [
    "Susun jaringan jadi 'level' dulu, lalu kirim",
    "kendaraan lewat banyak jalur sekaligus",
    "dalam satu fase.",
], "white", "#b45309", num="3")
box(6.7, y - 0.55, 5.1, 0.55, "#fef3c7", "#b45309")
ax.text(9.25, y - 0.275, "4   Ada gangguan: ubah kapasitas → hitung ulang dari nol",
        ha="center", va="center", fontsize=10, fontweight="bold", color="#78350f")

# ---------------- OUTPUT ----------------
column(12.7, 5.0, "OUTPUT", "hasil yang ditampilkan", "#047857", "#ecfdf5")
y = 8.05
y = card(12.9, y, 4.6, "Nilai Max-Flow", [
    "4.600 → 3.100 → 2.800 kendaraan/jam",
    "(kondisi awal → Event 1 → Event 2)",
], "white", "#047857")
y = card(12.9, y, 4.6, "Min-Cut (ruas penghambat)", [
    "V05→V19, V06→V22, V15→V20, V21→V22",
    "pada kondisi awal",
], "white", "#047857")
y = card(12.9, y, 4.6, "Metrik komputasi", [
    "waktu eksekusi, jumlah augmentasi,",
    "fase BFS (khusus Dinic), jalur aliran",
], "white", "#047857")
y = card(12.9, y, 4.6, "Tampilan Web GIS", [
    "peta JIS, ganti algoritma & skenario",
], "white", "#047857")

arrow(5.45, 6.45)
arrow(12.05, 12.65)

# ---------------- jalur file ----------------
box(0.3, 0.2, 17.4, 1.2, "#f1f5f9", "#64748b", lw=1.4)
ax.text(9, 1.12, "Jalur file di repository", ha="center", va="center", fontsize=11.5,
        fontweight="bold", color="#334155")
ax.text(9, 0.66,
        "case_22_konser_jis.yaml   →   scripts/run_maxflow.py (Python)   →   "
        "output/maxflow_case22.json   →   visualizer/gis.html (Web GIS)",
        ha="center", va="center", fontsize=11.2, color="#0f172a", family="monospace")
ax.text(9, 0.36, "Pengujian otomatis (pytest) memastikan Ford-Fulkerson dan Dinic menghasilkan nilai yang sama.",
        ha="center", va="center", fontsize=10, color="#475569")

fig.savefig(OUT, dpi=140, bbox_inches="tight", facecolor="white")
print("saved", OUT)

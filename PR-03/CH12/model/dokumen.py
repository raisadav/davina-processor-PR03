"""Bab 12: paket masukan dokumen campuran, inventaris, pencari kontradiksi, dan graf keterlacakan.

Paket masukan (CH12/paket_masukan) dibuat dari berkas proyek ini dengan nama netral D01..D16, supaya klasifikasi harus dibaca dari isi.
K1..K4 adalah paket kecil dengan SATU kontradiksi yang sengaja ditanam. Kuncinya di CH12/kunci_paket.csv.
Pakai: python3 CH12/model/dokumen.py paket     (membuat ulang paket; berkas acuan lain hanya dibaca)
"""
import csv, hashlib, pathlib, re, subprocess, sys

A = pathlib.Path(__file__).resolve().parents[2]
PAKET = A / "CH12/paket_masukan"
SRAM = pathlib.Path("/foss/pdks/ihp-sg13g2/libs.ref/sg13g2_sram")
NAMA_SRAM = "RM_IHPSG13_1P_256x32_c2_bm_bist"
LAPIS = {1: "1 normatif", 2: "2 proyek", 3: "3 model acuan", 4: "4 implementasi", 5: "5 bukti"}


def _bagian(f, mulai, n):
    """n baris sejak baris pertama yang memuat teks mulai."""
    b = (A / f).read_text(encoding="utf-8").splitlines(); i = next(i for i, x in enumerate(b) if mulai in x)
    return "\n".join(b[i:i + n]) + "\n"


# nama netral -> (isi, lapis benar, sumber)
def sumber():
    return {
        "D01.txt": ("Rujukan: The RISC-V Instruction Set Manual, Volume I: Unprivileged ISA, versi 20260120, RISC-V International.\nBagian yang dipakai: RV32I Base Integer Instruction Set, format R/I/S/B/U/J, aturan x0, alamat load dan store.\nIsi manual tidak disalin ke paket ini; hanya alamat rujukannya.\n", 1, "rujukan luar"),
        "D02.txt": (_bagian("requirements/HDS.md", "### HDS-CORE", 30), 2, "requirements/HDS.md"),
        "D03.txt": (_bagian("requirements/DECISION_RECORD.md", "## Hari 3", 16), 2, "requirements/DECISION_RECORD.md"),
        "D04.txt": (_bagian("CH10/JAWABAN.md", "## Batasan", 8), 2, "CH10/JAWABAN.md, ditulis Hari 2"),
        "D05.txt": (_bagian("CH11/model/arsitektur.py", "def langkah", 45), 3, "CH11/model/arsitektur.py"),
        "D06.txt": (_bagian("CH14/model/jadwal_pl.py", "def maju", 24), 3, "CH14/model/jadwal_pl.py"),
        "D07.txt": ((A / "CH11/rtl/edurv32_status_compose.sv").read_text(encoding="utf-8"), 4, "CH11/rtl/edurv32_status_compose.sv"),
        "D08.txt": ((A / "CH14/rtl/edurv32_pl_commit_gate.sv").read_text(encoding="utf-8"), 4, "CH14/rtl/edurv32_pl_commit_gate.sv"),
        "D09.txt": ((A / "CH14/assertions/sva_pl.sv").read_text(encoding="utf-8"), 5, "CH14/assertions/sva_pl.sv"),
        "D10.txt": ("\n".join((A / "evidence/chapter11/RTL11-005.log").read_text(encoding="utf-8").splitlines()[:40]) + "\n", 5, "evidence/chapter11/RTL11-005.log"),
        "D11.txt": ((A / "evidence/chapter11/MP11-CORE_coverage.csv").read_text(encoding="utf-8"), 5, "evidence/chapter11/MP11-CORE_coverage.csv"),
        "D12.txt": ((A / "evidence/chapter14/HDS14-001_pipa.csv").read_text(encoding="utf-8"), 5, "evidence/chapter14/HDS14-001_pipa.csv"),
        "D13.txt": ((A / "build/CH14/RTL14-005/sintesis.stat").read_text(encoding="utf-8")[-2600:], 5, "build/CH14/RTL14-005/sintesis.stat"),
        "D14.txt": (_bagian("CH09/uji.py", "TESTS = [", 12), 5, "CH09/uji.py"),
        "D15.txt": ((A / "evidence/chapter14/ISA14_GNU_SPIKE.log").read_text(encoding="utf-8"), 5, "evidence/chapter14/ISA14_GNU_SPIKE.log"),
        "D16.txt": ("Catatan rapat belajar, tanpa tanggal dan tanpa penulis.\nPipeline lima tahap sudah lebih cepat daripada single-cycle.\nReset PC ke 0x1000 supaya sama dengan contoh di buku.\n", 2, "dibuat untuk latihan: dokumen tanpa asal-usul"),
        "K1.txt": ("KUTIPAN ARSITEKTUR, revisi 1.0\nStore menyiapkan alamat, data, dan strobe di tahap MEM. Memori baru boleh berubah ketika token mencapai WB/COMMIT.\n", 2, "ADR-PL-002"),
        "K2.txt": ("KUTIPAN HDS, revisi 1.0\nHDS-PL-029: store TIDAK BOLEH menulis memori sebelum batas commit yang terkendali. Batas commit = tahap WB.\n", 2, "HDS-PL-029"),
        "K3.txt": ("POTONGAN RTL, edurv32_pl_commit_gate.sv\n  assign retire_o = valid_i && !berhenti_i;\n  assign accept_o = retire_o && (status_i == 5'b10000);\n  assign mem_we_o = accept_o && store_i;   // valid_i datang dari register MEM/WB\n", 4, "CH14/rtl/edurv32_pl_commit_gate.sv"),
        "K4.txt": ("HARAPAN UJI, revisi 0.9\nProgram: SW sebagai token pertama, fetch di siklus 1.\nHarapan: mem_write = 1 pada siklus 4.\n", 5, "ditanam: siklus 4 seharusnya siklus 5"),
    }


def buat_paket():
    PAKET.mkdir(parents=True, exist_ok=True)
    with open(A / "CH12/kunci_paket.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["id", "lapis", "sumber"])
        for n, (isi, l, s) in sumber().items():
            (PAKET / n).write_text(isi, encoding="utf-8", newline="\n"); w.writerow([n[:-4], LAPIS[l], s])
    print(len(sumber()), "berkas ->", PAKET.relative_to(A))


def inventaris(akar=PAKET):
    """Satu baris per berkas. Yang tidak tertulis di berkas ditulis 'unknown', tidak ditebak."""
    b = []
    for i, p in enumerate(sorted(pathlib.Path(akar).rglob("*"))):
        if not p.is_file(): continue
        d = p.read_bytes(); t = d[:6000].decode("utf-8", "ignore")
        rev = re.search(r"(?:revisi|revision|versi|Version)\s*:?\s*([0-9][\w.]*)", t); tgl = re.search(r"\b(20\d\d-\d\d-\d\d)\b|(\w{3} \w{3} +\d+ [\d:]+ 20\d\d)", t)
        st = "LULUS" if re.search(r"^STATUS +: LULUS", t, re.M) else "usang?" if "revisi 0." in t else "unknown"
        b.append([p.stem, p.relative_to(akar).as_posix(), len(d), hashlib.sha256(d).hexdigest()[:16], rev[1] if rev else "unknown", (tgl[1] or tgl[2]) if tgl else "unknown", st])
    return b


# ---------------------------------------------------------------- klaim yang bisa dibandingkan
def klaim():
    """(besaran, nilai ternormal, sumber, revisi). Diambil dengan regex dari berkas; klaim buku ditulis dengan nomor bagiannya."""
    t = lambda f: (A / f).read_text(encoding="utf-8")
    k = []
    def ambil(besaran, f, pola, ubah=lambda m: m[1], rev="berkas proyek"):
        m = re.search(pola, t(f), re.S); assert m, (besaran, f); k.append((besaran, ubah(m), f, rev))
    ambil("nilai reset PC", "requirements/HDS.md", r"HDS-PC-002[^\n]*?\b(0|00000000|0x0+)\b", lambda m: f"{int(m[1], 16):#x}")
    ambil("nilai reset PC", "CH07/rtl/edurv32_pc.sv", r"PC_RESET\s*=\s*32'[hd]([0-9a-fA-F_]+)", lambda m: f"{int(m[1].replace('_', ''), 16):#x}")
    k.append(("nilai reset PC", "0x1000", "buku 14.7.4, PC awal golden trace", "buku Bab 14")); ambil("nilai reset PC", "CH12/paket_masukan/D16.txt", r"Reset PC ke (0x\d+)", rev="unknown")
    ambil("instruksi di alamat 0 selama reset", "CH10/JAWABAN.md", r"Selama reset, instruksi di PC 0 (belum ditahan)", rev="Hari 2"); ambil("instruksi di alamat 0 selama reset", "CH11/rtl/edurv32_singlecycle_core.sv", r"(aktif_i\(rst_ni\)|aktif\s*=\s*rst_ni)", lambda m: "ditahan", "Hari 3")
    k.append(("kode state FSM asing", "COMMIT tanpa status", "buku Listing 13.3, cabang default", "buku Bab 13")); k.append(("kode state FSM asing", "dilaporkan sebagai illegal", "buku HDS-MC-045", "buku Bab 13"))
    k.append(("status misaligned", "satu bit gabungan", "buku 14.7, struct MEM/WB", "buku Bab 14")); k.append(("status misaligned", "akses dan target terpisah", "buku HDS-CORE-024, 025", "buku Bab 11"))
    ambil("siklus tulis store pertama", "CH12/paket_masukan/K4.txt", r"mem_write = 1 pada siklus (\d)", rev="0.9"); k.append(("siklus tulis store pertama", "5", "CH12/paket_masukan/K2.txt (WB = siklus 5)", "1.0"))
    ambil("data baca memori datang", "requirements/HDS.md", r"HDS-MEM-029[^\n]*(siklus yang sama)", rev="berkas proyek")
    d = SRAM / f"doc/{NAMA_SRAM}.txt"
    if d.exists() and "one-cycle data-access" in d.read_text(encoding="utf-8", errors="ignore"): k.append(("data baca memori datang", "sesudah tepi clock", f"datasheet {NAMA_SRAM}", "IHP 2025-08-21"))
    return k


def kontradiksi(k):
    """Hanya melaporkan 'nilainya berbeda'. Tidak memilih siapa yang benar."""
    o = []
    for b in dict.fromkeys(x[0] for x in k):
        v = [x for x in k if x[0] == b]
        o.append((b, "BEDA" if len({x[1] for x in v}) > 1 else "sama", " | ".join(f"{x[1]} ({x[2]}, {x[3]})" for x in v)))
    return o


# ---------------------------------------------------------------- graf keterlacakan
SIMPUL = {"N": ("Kebutuhan: prosesor harus bisa dipercaya\nsaat menjumpai instruksi yang tidak ia dukung", 0), "R": ("Requirement: instruksi ditolak\ntidak meninggalkan efek", 2), "AR": ("Arsitektur: satu gerbang commit\n(ADR-CTL-002, ADR-CORE-002)", 2), "H1": ("HDS-CORE-023\nstore ditahan", 2), "H2": ("HDS-CORE-022\nregister ditahan", 2), "H3": ("HDS-CORE-021\nPC ditahan", 2),
          "M": ("Model: arsitektur.py\nfungsi tahan()", 3), "RT": ("RTL: status_compose,\ncommit_compose, core", 4), "T": ("Uji: program 'berhenti'\nRTL11-005, MP11-CORE", 5), "MU": ("Mutan M9, M10, M11\ngagal seperti prediksi", 5), "SV": ("SVA: a_no_bad_store,\na_no_bad_rf_commit", 5), "D": ("Keputusan rilis\n(pembimbing)", 2), "TR": ("Penanganan trap\n(Bab 25)", 2), "PH": ("Bukti fisik:\ntiming, silikon", 5)}
SISI = [("N", "R", "disimpulkan"), ("R", "AR", "tertulis"), ("AR", "H1", "tertulis"), ("AR", "H2", "tertulis"), ("AR", "H3", "tertulis"), ("H1", "M", "tertulis"), ("H2", "M", "tertulis"), ("H3", "M", "tertulis"), ("H1", "RT", "tertulis"), ("H2", "RT", "tertulis"), ("H3", "RT", "tertulis"), ("M", "T", "tertulis"), ("RT", "T", "tertulis"), ("T", "MU", "tertulis"), ("RT", "SV", "tertulis"), ("T", "D", "celah"), ("R", "TR", "celah"), ("RT", "PH", "celah")]


def jalur(a, b, sah=("tertulis", "disimpulkan"), sudah=()):
    if a == b: return [list(sudah) + [a]]
    return [p for x, y, j in SISI if x == a and j in sah for p in jalur(y, b, sah, (*sudah, a))]


def dot():
    w = {0: "#EEEEEE", 1: "#EEEEEE", 2: "#EAF1FB", 3: "#FFF2CC", 4: "#E8F3E6", 5: "#F7E7F0"}; g = {"tertulis": "", "disimpulkan": ',style=dashed,label="disimpulkan"', "celah": ',style=dotted,color="#B00020",fontcolor="#B00020",label="celah"'}
    s = "".join(f'{k}[label="{t}",fillcolor="{w[l]}"];'.replace("\n", "\\n") for k, (t, l) in SIMPUL.items()); e = "".join(f"{a}->{b}[{g[j].lstrip(',')}];" for a, b, j in SISI)
    return 'digraph{rankdir=LR;nodesep=.25;ranksep=.45;node[shape=box,style="filled,rounded",color="#2F5597",fontname="Liberation Sans",fontsize=13];edge[fontname="Liberation Sans",fontsize=11,color="#444444",arrowsize=.7];' + s + e + "}"


if __name__ == "__main__" and sys.argv[1:] == ["paket"]: buat_paket()

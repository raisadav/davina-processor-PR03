#!/usr/bin/env python3
"""Membuat final/LAPORAN_HARIn.docx dari isi.md, isi2.md, atau isi3.md dan berkas bukti. Pemakaian: buat.py [1|2|3]"""
import csv, glob, os, re, subprocess, sys, zipfile
from lxml import etree
HARI = int(sys.argv[1]) if len(sys.argv) > 1 else 1
BAB = {1: range(7), 2: range(7, 11), 3: (11, 13, 14)}[HARI]      # Bab 12 tidak punya uji RTL
TANGGAL = {1: "30 Desember 2026", 2: "31 Desember 2026", 3: "1 Januari 2027"}[HARI]
B = "build/lap"; os.makedirs(B, exist_ok=True)
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"; q = lambda t: "{%s}%s" % (W, t)
baca = lambda p: open(p, encoding="utf-8").read()
esc = lambda s: s.replace("|", "\\|")
tab = lambda h, r: "\n".join(["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(str(c) for c in x) + " |" for x in r])

# ---- diagram
DOT = {
"datapath": '''digraph{rankdir=LR;nodesep=.3;ranksep=.3;node[shape=box,style="filled,rounded",fillcolor="#EAF1FB",color="#2F5597",fontname="Liberation Sans",fontsize=18,margin=".14,.1"];edge[fontname="Liberation Sans",fontsize=15,color="#444444",arrowsize=.7];
w[label="Kata mesin\\n32 bit",fillcolor="#FFF6DD",color="#B8860B"];f[label="Pengambil field\\nBab 6"];d[label="Decoder ALU\\nBab 6"];r[label="Register file\\n32 x 32 bit\\nBab 5"];a[label="ALU\\nBab 4"];h[label="Hasil\\ndan flag",fillcolor="#E8F5E9",color="#2E7D32"];
w->f;f->d[label="opcode\nfunct3\nfunct7"];f->r[label="rs1, rs2"];d->a[label="kode ALU"];r->a[label="data rs1\ndata rs2"];a->h;}''',
"fsm": '''digraph{rankdir=LR;nodesep=.45;ranksep=.35;node[shape=ellipse,style=filled,fillcolor="#EAF1FB",color="#2F5597",fontname="Liberation Sans",fontsize=17];edge[fontname="Liberation Sans",fontsize=14,color="#444444",arrowsize=.8];
{rank=same;s;IDLE;x}s[shape=point,width=.14];x[label="kode 4-7",style="filled,dashed",fillcolor="#FDECEA",color="#C62828"];s->IDLE[label=" reset"];x->IDLE[label=" pulih"];IDLE->LOAD[label="start_i"];LOAD->EXECUTE[label="load_\ncomplete_i"];EXECUTE->DONE[label="execute_\ncomplete_i"];DONE->IDLE[label="selalu"];}'''}
for n, s in DOT.items(): subprocess.run(["dot", "-Tpng", "-Gdpi=220", "-o", f"{B}/{n}.png"], input=s.encode(), check=True)

if HARI == 2:
    import cairosvg
    for n, s in dict(bab7="CH07/diagram/next_pc", bab8="CH08/diagram/datapath", bab9="CH09/diagram/kontrol", bab9s="CH09/diagram/status", bab10="CH10/diagram/jalur_memori", bab10b="CH10/diagram/jalur_byte").items(): cairosvg.svg2png(url=s + ".svg", write_to=f"{B}/{n}.png", output_width=1800)

if HARI == 3:
    import cairosvg
    for n, s in dict(bab11="CH11/diagram/inti", bab13="CH13/diagram/fsm_fase", bab13b="CH13/diagram/register_sementara", bab14="CH14/diagram/pipa", tiga_inti="CH14/diagram/tiga_inti").items(): cairosvg.svg2png(url=s + ".svg", write_to=f"{B}/{n}.png", output_width=1800)

# ---- data bukti
mani, mutan = {}, []
for b in BAB:
    for r in csv.DictReader(open(f"evidence/chapter{b:02}/manifest.csv", encoding="utf-8")): mani.setdefault((b, r["latihan"]), []).append(r)
NAMA = {}
for (b, i) in mani:
    t = baca(f"evidence/chapter{b:02}/{i}.log")
    NAMA[i] = re.search(r"LATIHAN\s*: \S+ - (.+)", t)[1]
    for m in re.finditer(r"^  \[OK   \] mutan (\w+) FAIL -> (.+?) \| (FAIL.*)$", t, re.M): mutan.append((b, i, m[1], m[2], m[3]))
    galat = [r for r in mani[b, i] if r["hasil"] != "OK"]
    assert not galat, galat
for (b, i), r in mani.items(): assert sum(m[1] == i for m in mutan) == sum(bool(re.fullmatch(r"mutan \w+ FAIL", x["pemeriksaan"])) for x in r), i
cek = lambda b, i: next(int(re.search(r"(\d+) pemeriksaan", r["rincian"])[1]) for r in mani[b, i] if r["pemeriksaan"].startswith("PASS awal"))
nmut = lambda i: sum(m[1] == i for m in mutan)
sva = {r["latihan"] for p in glob.glob("evidence/chapter??/manifest_sva.csv") for r in csv.DictReader(open(p, encoding="utf-8"))}
cov = list(csv.reader(open("evidence/coverage_hari1.csv", encoding="utf-8")))
kecil = lambda i: re.sub(r"\s*\(release candidate\)", "", i)
ribu = lambda n: f"{n:,}".replace(",", ".")
if HARI == 1:
    m80 = re.search(r"(\d+)/(\d+) latihan dan mini-project", baca("evidence/chapter00/REPRODUKSI.log")).groups()
    nb = sum(int(x) for x in re.findall(r"PASS NB CH0\d: \d+/(\d+)", baca("evidence/chapter00/REPRODUKSI.log")))
else:
    m = baca("final/MATRIKS_TUGAS.md"); m = m.split("## Bab 11 ")[1] if HARI == 3 else m.split("## Bab 7 ")[1].split("## Bab 11 ")[0]
    s = [x for x in re.findall(r"^\| ((?:NB|RTL|ISA|DOC|SYS|HDS)\d+-\d+(?: Challenge)?|Mini-project [^|]+?) \| (\w+)[^|]* \|", m, re.M)]
    m80 = (sum(x[1] == "DONE" for x in s), len(s)); k = [re.search(r"PASS NB CH\d\d: (\d+)/(\d+)", baca(f"CH{b:02}/notebook/NB_CH{b:02}.ipynb")).groups() for b in (range(11, 15) if HARI == 3 else BAB)]
    assert all(x == y for x, y in k); nb = sum(int(x) for x, _ in k)

def ringkas():
    J = {0: "Sebelum membangun prosesor", 1: "Bit menjadi perangkat keras", 2: "Logika kombinasional", 3: "Logika sekuensial", 4: "Aritmetika dan ALU", 5: "Register file", 6: "Encoding dan decode", 7: "Program counter dan alur kontrol", 8: "Datapath satu siklus", 9: "Unit kontrol", 10: "Load, store, dan memori", 11: "Prosesor single-cycle", 13: "Prosesor multi-cycle", 14: "Pipeline lima tahap"}
    R = []
    for b in BAB:
        L = [i for (x, i) in mani if x == b]
        R.append((b, J[b], f"{len(L)} dari {len(L)} lulus", ribu(sum(cek(b, i) for i in L)), f"{sum(nmut(i) for i in L)} dari {sum(nmut(i) for i in L)}"))
    if HARI == 3: R.insert(1, (12, "Dokumen teknik", "tanpa RTL baru", "-", "-"))
    n = len(mani); R.append(("", "**Jumlah**", f"**{n} dari {n} lulus**", f"**{ribu(sum(cek(*k) for k in mani))}**", f"**{len(mutan)} dari {len(mutan)}**"))
    return tab(["Bab", "Materi", "Uji RTL", "Pemeriksaan", "Mutan tertangkap"], R) + f"\n\nSelain uji RTL, notebook menjalankan {nb} pemeriksaan otomatis dan semuanya lulus. Dari {m80[1]} latihan dan mini-project Bab {BAB[0]} sampai {BAB[-1]} di buku, {m80[0]} " + ("sudah dikerjakan dan punya bukti." if HARI == 3 else "punya bukti lulus.")
def hasil(b):
    b = int(b); return "{{TABEL Hasil uji RTL Bab %d}}\n" % b + tab(["Latihan", "Isi", "Pemeriksaan", "Mutan tertangkap", "Hasil"], [(i, esc(kecil(NAMA[i])), ribu(cek(b, i)), f"{nmut(i)} dari {nmut(i)}", "LULUS") for (x, i) in mani if x == b])
def tmutan(b, *ids):
    R = [((f"{i} " if len(ids) > 1 else "") + m, esc(d), "`" + esc(re.sub(r"^FAIL t=\d+ ", "", g)) + "`") for x, i, m, d, g in mutan if i in ids]
    assert R; return tab(["Mutan", "Kesalahan", "Kegagalan pertama"], R)
def tcsv(p, n=99):
    r = list(csv.reader(open("evidence/" + p, encoding="utf-8")))
    B_ = lambda h: "`" + h + "`" if "[" in h else {"op": "Operasi", "ps": "Waktu (ps)", "operation_i": "Kode ALU"}.get(h, h if re.match(r"(a|b|rs\d|rd.*)$", h) else h[0].upper() + h[1:])
    return tab([B_(h) for h in r[0]], [[esc(c) for c in x] for x in r[1:int(n) + 1]])
def aluops():
    r = [x.split() for x in open("evidence/chapter04/ALU_vektor.txt")]
    N = "ADD SUB AND OR XOR SLL SRL SRA SLT SLTU".split(); A = "A + B|A - B|A dan B per bit|A atau B per bit|A eksklusif-atau B|geser kiri|geser kanan, isi nol|geser kanan, isi tanda|1 bila A < B, signed|1 bila A < B, unsigned".split("|")
    o = []
    for k, n in enumerate(N):
        v = next(x for x in r if int(x[2], 16) == k and x[0].upper() == "80000000" and x[1].upper() == "00000001")
        o.append((k, n, A[k], v[3].upper()))
    return tab(["Kode", "Operasi", "Arti", "Hasil untuk A = 80000000, B = 1"], o)
def imm():
    R = {}
    for x in csv.DictReader(open("evidence/chapter06/NB6-002_batas.csv", encoding="utf-8")):
        assert x["sama"] == "True"; R.setdefault(x["format"], {})[x["kasus"]] = x
    return tab(["Format", "Minimum", "Kata", "Maksimum", "Kata", "Dibangun ulang"], [(f, v["minimum"]["nilai asli"], v["minimum"]["kata"], v["maksimum"]["nilai asli"], v["maksimum"]["kata"], "sama") for f, v in R.items()])
def jejak():
    N = "add sub and or xor sll srl sra slt sltu".split(); R = []
    for m in re.finditer(r"^JEJAK (\S+)\s+(\w{8}) rd=x(\d+) rs1=x(\d+) rs2=x(\d+) op=(\d) r-valid=1 ilegal=0 a=(\w+) b=(\w+) hasil=(\w+) \(harap (\w+)\)", baca("evidence/chapter06/RTL6-005.log"), re.M):
        assert m[9] == m[10]
        if not m[1].startswith("jangkar-sub") and m[1] not in N + ["x0-rs1"]: continue
        o = "add" if m[1] == "x0-rs1" else m[1].replace("jangkar-", "")
        r = (m[2].upper(), f"{o} x{m[3]}, x{m[4]}, x{m[5]}", m[7].upper(), m[8].upper(), m[6], m[9].upper())
        if r not in R: R.append(r)
        if m[1] == "x0-rs1": break
    assert len(R) == 12, len(R); R.sort(key=lambda r: r[0] != "00C283B3"); return tab(["Word", "Instruksi", "Data rs1", "Data rs2", "Kode ALU", "Hasil"], R)
def coverage(b):
    r = [x[1:] for x in cov if x[0] == b]
    if b == "6":
        for n, i in (("OP", "RTL6-003"), ("OP-IMM", "RTL6-004")):
            d = list(csv.DictReader(open(f"evidence/chapter06/{i}_matriks.csv", encoding="utf-8"))); assert all(x["beda"] == "0" for x in d)
            r.append((f"{n}: kombinasi sah / ilegal", f"{sum(x['rtl_sah'] == '1' for x in d)} / {sum(x['rtl_ilegal'] == '1' for x in d)}"))
    return tab(["Titik coverage", "Hasil"], r)
def jprog(a):
    b = int(a); R = []
    for x in csv.DictReader(open(f"evidence/chapter{b:02}/MP{b:02}-PROGRAM_jejak.csv", encoding="utf-8")):
        tulis = x["tulis" if b == 9 else "tulis_rf"] == "1"; r = [x["pc"].upper(), "`" + x["instruksi"].replace("_", " ").replace(".-", ".\u2011") + "`", f"x{x['rd']} = {x['writeback'].upper()}" if tulis else "-"]
        if b == 10: r.append(f"tulis {x['mem_addr'].upper()}, strobe {x['wstrb']}" if x["tulis_mem"] == "1" else f"baca {x['mem_addr'].upper()}" if x["baca"] == "1" else "-")
        R.append(r + [x["next_pc"].upper() if x["commit"] == "1" else "berhenti"])
    return tab(["PC", "Instruksi", "Register ditulis"] + (["Memori"] if b == 10 else []) + ["PC berikutnya"], R)
def cov2(a):
    if a == "8":
        r = list(csv.reader(open("evidence/chapter08/RTL8-005_coverage.csv", encoding="utf-8")))[1:]; K = {}
        for k, b, n in r: K.setdefault(k, []).append(int(n))
        N = {"ALU-A": "Sumber ALU-A", "ALU-B": "Sumber ALU-B", "WB": "Sumber writeback", "alias": "Hubungan rd dengan rs1, rs2, x0", "we": "Izin tulis 0 dan 1", "ALU": "Kode operasi ALU ilegal", "PC + imm": "Tanda immediate pada PC + imm", "A x B": "ALU-A x ALU-B", "WB x we": "Writeback x izin tulis", "alias x WB": "Hubungan rd x writeback", "operasi x rute": "Operasi ALU x rute"}
        return tab(["Kelompok", "Bin", "Terisi", "Paling sedikit"], [(N[k], len(v), sum(n > 0 for n in v), min(v)) for k, v in K.items()])
    r = list(csv.DictReader(open("evidence/chapter10/RTL10-005_coverage.csv", encoding="utf-8"))); assert all(int(x["jumlah"]) for x in r); f = lambda p: [int(x["jumlah"]) for x in r if re.search(p, x["bin"])]
    K = [("Load dan store di setiap offset yang sah", r"^[LS]\w+ offset"), ("Akses ditolak karena alamat", "ditolak"), ("Bit tanda data load 0 dan 1", "bit tanda"), ("Offset negatif, positif, dan alamat berputar", "offset (neg|pos)|2\\^32"), ("Load ke x0 dan rd = rs1", "^load "), ("funct3 memori yang ilegal", "funct3 ilegal"), ("Kelas non-memori", "^kelas"), ("Status", "^status")]
    assert sum(len(f(p)) for _, p in K) == len(r), (sum(len(f(p)) for _, p in K), len(r)); return tab(["Yang dicakup", "Bin", "Terisi", "Paling sedikit"], [(n, len(f(p)), len(f(p)), min(f(p))) for n, p in K])
STATUS = {"00000010": "diterima", "00000008": "ditunda", "00000004": "tidak sah", "00000002": "alamat data tidak rata", "00000001": "target tidak rata"}
FIELD = dict(next_pc="PC berikutnya", pc="PC yang dilaporkan", rd_we="izin tulis register", rd="register tujuan", mem_addr="alamat memori", mem_read="permintaan baca", mem_write="izin tulis memori", mem_wstrb="strobe store", status="status")
def manusia(g):
    """Ubah pesan kegagalan testbench menjadi kalimat pendek; angkanya tetap dari log."""
    u = lambda i: f"instruksi ke-{int(i) + 1}"; h = lambda x: (x.lstrip("0") or "0").upper()
    if m := re.search(r"FIRST DIVERGENCE program=(\S+) baris=(\d+) .*field=(\w+) expected=(\w+) actual=(\w+)", g):
        a, b = (STATUS[x] if m[3] == "status" else f"x{int(x, 16)}" if m[3] == "rd" else ("ada" if int(x, 16) else "tidak ada") if m[3] in ("rd_we", "mem_read", "mem_write") else h(x) for x in (m[4], m[5]))
        return f"Program {m[1]}, {u(m[2])}: {FIELD[m[3]]} seharusnya {a}, ternyata {b}"
    if m := re.search(r"RESET program=(\S+) (\S+) berubah selama reset: semula=(\w+) sekarang=(\w+)", g): return f"Program {m[1]}: {m[2].replace('mem[0000', 'memori [')} berubah dari {h(m[3])} menjadi {h(m[4])} saat reset masih aktif"
    if m := re.search(r"(PC|REGISTER) DINI program=(\S+) baris=(\d+) \S+ sesudah (\w+): (?:(x\d+) )?(\w+) menjadi (\w+)", g): return f"Program {m[2]}, {u(m[3])}: {m[5] or 'PC'} sudah berubah dari {h(m[6])} menjadi {h(m[7])} sesudah {m[4]}"
    if m := re.search(r"EFEK DINI program=(\S+) baris=(\d+) .*state=(\w+)", g): return f"Program {m[1]}, {u(m[2])}: memori sudah ditulis di {m[3]}"
    if m := re.search(r"TIDAK DITAHAN program=(\S+) baris=(\d+) (\w+) berubah sesudah (\w+): (\w+) menjadi (\w+)", g): return f"Program {m[1]}, {u(m[2])}: {m[3]} berubah dari {h(m[5])} menjadi {h(m[6])} sesudah {m[4]}"
    if m := re.search(r"REGISTER SEMENTARA program=(\S+) baris=(\d+) .*state=(\w+) field=(\w+) expected=(\w+) actual=(\w+)", g): return f"Program {m[1]}, {u(m[2])}: di {m[3]}, {m[4]} seharusnya {h(m[5])}, ternyata {h(m[6])}"
    if m := re.search(r"JADWAL program=(\S+) baris=(\d+) siklus_ke=(\d+) .*expected=(\w+) actual=(\w+)", g): return f"Program {m[1]}, {u(m[2])}, siklus ke-{m[3]}: seharusnya {m[4]}, ternyata {m[5]}"
    if m := re.search(r"JADWAL program=(\S+) siklus=(\d+) .*expected=(\d+) actual=(\d+)", g): return f"Program {m[1]}, siklus {m[2]}: tahap yang terisi seharusnya {m[3]}, ternyata {m[4]}"
    if m := re.search(r"GANGGUAN kode=(\d) tidak dilaporkan: state=(\w+)", g): return f"Kode langkah {m[1]} yang tidak dikenal menuju {m[2]} tanpa dilaporkan"
    if m := re.search(r"RESET DALAM program=(\S+) sesudah (\d+) siklus: occupancy=(\d+)", g): return f"Program {m[1]}: sesudah reset, tahap yang terisi {m[3]}, seharusnya kosong"
    if m := re.search(r"EFEK TANPA COMMIT program=(\S+) siklus=(\d+) .*rd=(x\d+)", g): return f"Program {m[1]}, siklus {m[2]}: {m[3]} ditulis padahal belum ada yang commit"
    if m := re.search(r"WAKTU COMMIT program=(\S+) siklus=(\d+)", g): return f"Program {m[1]}, siklus {m[2]}: ada commit padahal seharusnya tidak ada"
    raise SystemExit("pesan tidak dikenal: " + g)
def mutan3(a):
    R = [(m, esc(d), manusia(g)) for x, i, m, d, g in mutan if i in a.split()[1:]]; assert R; return tab(["Mutan", "Kesalahan yang disisipkan", "Tanda pertama"], R)
def cov3(a):
    b, i = a.split(); r = list(csv.DictReader(open(f"evidence/chapter{b}/{i}_coverage.csv", encoding="utf-8"))); pakai = set(); R = []
    K = [("Ke-37 instruksi", r"^instruksi "), ("Branch diambil dan tidak diambil", r"^b\w+ (tidak )?diambil"), ("JAL dan JALR, dengan dan tanpa link", "^JALR? "), ("Load dan store di setiap posisi byte", r"^[ls]\w+ offset"), ("x0 dan register yang sama", "^(load ke x0|sumber x0|rd = )"), ("Status instruksi", r"^status \w+$"), ("Store lalu load di alamat sama", "^store lalu"), ("Arah lompatan", "^belok"),
         ("Langkah multi-cycle", "^state "), ("Perpindahan langkah", "^transisi "), ("Lama instruksi 3, 4, 5 siklus", "^jadwal "), ("Jenis perubahan saat COMMIT", "^efek commit"), ("Penolakan pada langkah akhir", "setelah . siklus"),
         ("Jumlah tahap yang terisi, 0 sampai 5", "^occupancy"), ("Setiap tahap terisi dan kosong", "^(IF|ID|EX|MEM|WB) (valid|kosong)"), ("Jenis instruksi di EX, MEM, dan WB", "^kelas "), ("Commit berurutan dan berjarak", "^commit ber"), ("Status di tahap WB", "^status .* di WB")]
    for n, p in K:
        v = [(x["bin"], int(x["jumlah"])) for x in r if re.search(p, x["bin"])]
        if v: assert not pakai & {k for k, _ in v}, n; pakai |= {k for k, _ in v}; R.append((n, len(v), sum(c > 0 for _, c in v), ribu(min(c for _, c in v))))
    assert len(pakai) == len(r), [x["bin"] for x in r if x["bin"] not in pakai]; assert all(x[1] == x[2] for x in R)
    if b == "13": R = [x for x in R if x[0] in ("Langkah multi-cycle", "Perpindahan langkah", "Lama instruksi 3, 4, 5 siklus", "Jenis perubahan saat COMMIT", "Penolakan pada langkah akhir")]
    return tab(["Yang dicakup", "Keadaan", "Terisi", "Paling sedikit"], R)
def pipa(p):
    N = {"00001000": "ADDI", "00001004": "XOR", "00001008": "ORI"}; R = []
    for x in csv.DictReader(open("evidence/" + p, encoding="utf-8")):
        v = x["valid_IF_ID_EX_MEM_WB"]; R.append([x["siklus"]] + [N.get(x[s], "-") if v[k] == "1" else "-" for k, s in enumerate(("IF", "ID", "EX", "MEM", "WB"))] + [f"x{x['rd']} = {int(x['rd_data'], 16)}" if x["rf_we"] == "1" else "tidak ada"])
    return tab(["Siklus", "IF", "ID", "EX", "MEM", "WB", "Register yang berubah"], R)
def kode(a):
    p, x, y, j = a.split("|"); t = baca(p).split("\n"); s = next(k for k, l in enumerate(t) if x in l); e = next(k for k in range(s, len(t)) if y in t[k])
    if HARI > 1: t = [re.sub(r" {3,}//", "  //", l) for l in t]
    return f"::: {{custom-style=\"KodeJudul\"}}\nKode: {j} (`{p}`)\n:::\n\n```\n" + "\n".join(t[s:e + 1]) + "\n```"

F = dict(MUTAN3=mutan3, COV3=cov3, PIPA=pipa, JPROG=jprog, COV2=cov2, RINGKAS=lambda a: ringkas(), HASIL=hasil, MUTAN=lambda a: tmutan(*a.split()), CSV=lambda a: tcsv(*a.split()), ALUOPS=lambda a: aluops(), IMM=lambda a: imm(), JEJAK=lambda a: jejak(), COVERAGE=coverage, KODE=kode,
         SEMUAMUTAN=lambda a: tab(["Latihan", "Mutan", "Kesalahan yang disisipkan"], [(i, m, esc(d)) for _, i, m, d, _ in mutan]))
isi = baca(f"tools/laporan/isi{HARI if HARI > 1 else ''}.md")
isi = re.sub(r"\{\{([A-Z][A-Z0-9]*)(?: ([^}]*(?:\}(?!\})[^}]*)*))?\}\}", lambda m: F[m[1]](m[2] or "") if m[1] in F else m[0], isi)
G = {k: n for n, k in enumerate(re.findall(r"\{\{GAMBAR ([^|]+)\|", isi), 1)}; nt = 0
def cap(m):
    global nt; nt += 1; return f"::: {{custom-style=\"JudulTabel\"}}\nTabel {nt}. {m[1]}\n:::\n"
bab, n2 = None, 0
def nomor(m):
    global bab, n2
    if m[1] == "#": k = re.match(r"Bab (\d+)", m[2]); bab, n2 = (k[1] if k else None), 0; return m[0]
    n2 += 1; return f"## {bab}.{n2} {m[2]}" if bab else m[0]
isi = re.sub(r"^(##?) (.+)$", nomor, isi, flags=re.M)
isi = re.sub(r"\{\{TABEL (.+?)\}\}\n", cap, isi)
isi = re.sub(r"\{\{GAMBAR ([^|]+)\|([^|]+)\|([\d.]+)\}\}", lambda m: f"::: {{custom-style=\"Gambar\"}}\n![]({B}/{m[1]}.png){{width={m[3]}cm}}\n:::\n\n::: {{custom-style=\"JudulGambar\"}}\nGambar {G[m[1]]}. {m[2]}\n:::", isi)
isi = re.sub(r"\{\{g:(\w+)\}\}", lambda m: f"Gambar {G[m[1]]}", isi)
assert "{{" not in re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", isi, flags=re.S)), re.findall(r"\{\{[^`]{0,40}", isi)[:3]
isi = re.sub(r"^(\|.*)\n(?=\S)(?!\|)", r"\1\n\n", isi, flags=re.M)
open(f"{B}/laporan.md", "w", encoding="utf-8").write(isi)
subprocess.run(["pandoc", "-f", "markdown-auto_identifiers+pipe_tables", "--no-highlight", "-t", "docx", "-o", f"{B}/dasar.docx", f"{B}/laporan.md"], check=True)

# ---- perapian
z = zipfile.ZipFile(f"{B}/dasar.docx"); D = {n: z.read(n) for n in z.namelist() if not n.endswith("/")}
doc = etree.fromstring(D["word/document.xml"]); sty = etree.fromstring(D["word/styles.xml"]); body = doc.find(q("body"))
X = lambda s: etree.fromstring(f'<r xmlns:w="{W}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">{s}</r>')[:]
def gaya(i, nama, ppr, rpr, dasar="Normal", tipe="paragraph"):
    for o in sty.findall(q("style")):
        if o.get(q("styleId")) == i or o.find(q("name")).get(q("val")).lower() == nama.lower(): sty.remove(o)
    d = ' w:default="1"' if i == "Normal" else ""; b = "" if i == "Normal" or tipe == "character" else f'<w:basedOn w:val="{dasar}"/>'
    sty.append(X(f'<w:style w:type="{tipe}"{d} w:styleId="{i}"><w:name w:val="{nama}"/>{b}<w:qFormat/>' + (f"<w:pPr>{ppr}</w:pPr>" if tipe == "paragraph" else "") + f"<w:rPr>{rpr}</w:rPr></w:style>")[0])
TNR = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>'; KODE = '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/>'
sz = lambda n: f'<w:sz w:val="{n*2:g}"/><w:szCs w:val="{n*2:g}"/>'; sp = lambda a, b, l=240: f'<w:spacing w:before="{a}" w:after="{b}" w:line="{l}" w:lineRule="auto"/>'
dd = sty.find(q("docDefaults"));  sty.remove(dd); sty.insert(0, X(f'<w:docDefaults><w:rPrDefault><w:rPr>{TNR}{sz(12)}<w:lang w:val="id-ID"/></w:rPr></w:rPrDefault><w:pPrDefault/></w:docDefaults>')[0])
gaya("Normal", "Normal", sp(0, 120, 288), TNR + sz(12))
for i, n in (("BodyText", "Body Text"), ("FirstParagraph", "First Paragraph")): gaya(i, n, '<w:jc w:val="both"/>', "")
gaya("Compact", "Compact", sp(20, 60), "")
for l, s, a in ((1, 16, 0), (2, 13, 240), (3, 12, 200)): gaya(f"Heading{l}", f"heading {l}", "<w:keepNext/><w:keepLines/>" + ("<w:pageBreakBefore/>" if l == 1 else "") + sp(a, 120) + f'<w:outlineLvl w:val="{l-1}"/>', TNR + "<w:b/>" + sz(s))
gaya("Gambar", "Gambar", "<w:keepNext/>" + sp(120, 40) + '<w:jc w:val="center"/>', ""); gaya("JudulGambar", "JudulGambar", sp(0, 200) + '<w:jc w:val="center"/>', sz(10))
gaya("JudulTabel", "JudulTabel", "<w:keepNext/>" + sp(120, 60) + '<w:jc w:val="center"/>', sz(10)); gaya("KodeJudul", "KodeJudul", "<w:keepNext/>" + sp(160, 60), sz(10)); gaya("SelTabel", "SelTabel", sp(20, 20), sz(10))
gaya("SourceCode", "Source Code", '<w:keepLines/><w:pBdr>' + "".join(f'<w:{e} w:val="single" w:sz="4" w:space="4" w:color="BFBFBF"/>' for e in ("top", "left", "bottom", "right")) + '</w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="F7F7F7"/>' + sp(0, 160) + '<w:ind w:left="100" w:right="100"/>', KODE + sz(8))
gaya("VerbatimChar", "Verbatim Char", "", KODE + sz(9.5), tipe="character")
gaya("TOC1", "toc 1", '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9070"/></w:tabs>' + sp(20, 0), "<w:b/>" + sz(10)); gaya("TOC2", "toc 2", '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9070"/></w:tabs>' + sp(0, 0) + '<w:ind w:left="280"/>', sz(9.5))
gaya("Sampul", "Sampul", sp(0, 160) + '<w:jc w:val="center"/>', "")
gaya("JudulIsi", "JudulIsi", sp(0, 160), "<w:b/>" + sz(16)); gaya("Kepala", "Kepala", sp(0, 0), sz(9) + '<w:color w:val="595959"/>')

LEBAR = 9070; teks = lambda e: "".join(e.itertext())
for t in body.findall(q("tbl")):
    R = t.findall(q("tr")); n = len(R[0].findall(q("tc"))); C = [[teks(c) for c in r.findall(q("tc"))] for r in R]
    fs = 8.5 if n >= 8 or any("zncvi" in x or "=" in x and len(x) > 60 for r in C for x in r) else 10
    lb = lambda w: sum(1.35 if c.isupper() or c in "_=" else 1 for c in w); kata = [max(max((lb(w) for w in x[k].split() or [""]), default=1) for x in C) for k in range(n)]; pj = [max(len(x[k]) for x in C) for k in range(n)]
    lo = [w * fs * 11.5 + 250 for w in kata]; ideal = [max(a, min(p, 60) * fs * 10.5 + 250) for a, p in zip(lo, pj)]
    if sum(ideal) <= LEBAR: s = (min(LEBAR, sum(ideal) * 1.25)) / sum(ideal); w = [i * s for i in ideal]
    else:
        if sum(lo) > LEBAR: lo = [l * LEBAR / sum(lo) for l in lo]
        sisa = LEBAR - sum(lo); beda = [max(i - l, 0) for i, l in zip(ideal, lo)]; w = [l + sisa * b / (sum(beda) or 1) for l, b in zip(lo, beda)]
    w = [int(x) for x in w]
    old = t.find(q("tblPr")); t.remove(old); gr = t.find(q("tblGrid")); t.remove(gr) if gr is not None else None
    bd = "".join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="7F7F7F"/>' for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
    pr, g = X(f'<w:tblPr><w:tblW w:w="{sum(w)}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{bd}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="85" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>' + "".join(f'<w:gridCol w:w="{x}"/>' for x in w) + "</w:tblGrid>")
    t.insert(0, g); t.insert(0, pr)
    for k, r in enumerate(R):
        o = r.find(q("trPr")); r.remove(o) if o is not None else None
        r.insert(0, X("<w:trPr><w:cantSplit/>" + ("<w:tblHeader/>" if k == 0 else "") + "</w:trPr>")[0])
        for j, c in enumerate(r.findall(q("tc"))):
            o = c.find(q("tcPr")); c.remove(o) if o is not None else None
            c.insert(0, X(f'<w:tcPr><w:tcW w:w="{w[j]}" w:type="dxa"/>' + ('<w:shd w:val="clear" w:color="auto" w:fill="DCE6F1"/>' if k == 0 else "") + '<w:vAlign w:val="center"/></w:tcPr>')[0])
            for p in c.findall(q("p")):
                o = p.find(q("pPr")); p.remove(o) if o is not None else None
                p.insert(0, X('<w:pPr><w:pStyle w:val="SelTabel"/>' + ("<w:keepNext/>" if k < len(R) - 1 and (len(R) <= 14 or k == 0) else "") + "</w:pPr>")[0])
                for u in p.iter(q("r")):
                    rp = u.find(q("rPr")); mono = rp is not None and rp.find(q("rStyle")) is not None
                    if rp is None: rp = etree.SubElement(u, q("rPr")); u.insert(0, rp)
                    if k == 0 and rp.find(q("b")) is None: rp.append(etree.Element(q("b")))
                    for e in X(sz(fs - .5 if mono else fs)): rp.append(e)
    nx = t.getnext()
    if nx is not None and nx.tag == q("p"):
        pp = nx.find(q("pPr"))
        if pp is not None and pp.find(q("spacing")) is None and not pp.find(q("pStyle")).get(q("val")).startswith("Heading"):
            s = X('<w:spacing w:before="200"/>')[0]; pp.find(q("pStyle")).addnext(s) if pp.find(q("keepNext")) is None else pp.find(q("keepNext")).addnext(s)
P = lambda t, s, r="": f'<w:p><w:pPr><w:pStyle w:val="{s}"/></w:pPr><w:r><w:rPr>{r}</w:rPr><w:t xml:space="preserve">{t}</w:t></w:r></w:p>'
fld = lambda c, i="": f'<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> {c} </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>{i}</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>'
sampul = '<w:p><w:pPr><w:pStyle w:val="Sampul"/><w:spacing w:before="2600"/></w:pPr></w:p>' + P(f"LAPORAN HARI {HARI}", "Sampul", "<w:b/>" + sz(24)) + P(f"Processor Design Bab {BAB[0]} sampai {BAB[-1]}", "Sampul", "<w:b/>" + sz(16)) + P({1: "Dari gerbang logika sampai kata mesin yang memilih operasi ALU", 2: "Dari program counter sampai program yang membaca dan menulis memori", 3: "Satu hasil yang sama, tiga cara mengerjakannya"}[HARI], "Sampul", "<w:i/>" + sz(13)) \
    + '<w:p><w:pPr><w:pStyle w:val="Sampul"/><w:spacing w:before="1800"/></w:pPr></w:p>' + P("Disusun oleh", "Sampul") + P("Davina Raisa Azahra", "Sampul", "<w:b/>" + sz(14)) + P("Portofolio PR-03", "Sampul") + '<w:p><w:pPr><w:pStyle w:val="Sampul"/><w:spacing w:before="1800"/></w:pPr></w:p>' + P(TANGGAL, "Sampul")
if HARI < 3: sampul += '<w:p><w:pPr><w:pStyle w:val="JudulIsi"/><w:pageBreakBefore/></w:pPr><w:r><w:t>Daftar Isi</w:t></w:r></w:p><w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>' + fld('TOC \\o "1-2" \\h \\z \\u', "Klik kanan, lalu Update Field.") + "</w:p>"
for k, e in enumerate(X(sampul)): body.insert(k, e)
if HARI == 3:
    butir = next(p.find(q("pPr")).find(q("numPr")).find(q("numId")).get(q("val")) for p in body.findall(q("p")) if p.find(q("pPr")) is not None and p.find(q("pPr")).find(q("numPr")) is not None); tanpa_nomor = False
    for p in body.findall(q("p")):
        pp = p.find(q("pPr")); g_ = pp.find(q("pStyle")).get(q("val")) if pp is not None and pp.find(q("pStyle")) is not None else ""
        if g_ == "Heading1": pp.append(X('<w:jc w:val="center"/>')[0]); tanpa_nomor = teks(p) in ("Pendahuluan", "Penutup")
        if g_ == "Heading2" and tanpa_nomor: pp.find(q("pStyle")).addnext(X(f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{butir}"/></w:numPr>')[0])
o = body.find(q("sectPr")); body.remove(o) if o is not None else None
R_ = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
body.append(X('<w:sectPr>' + ('<w:headerReference w:type="default" r:id="rIdH1"/>' if HARI < 3 else "") + '<w:footerReference w:type="default" r:id="rIdF1"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1418" w:right="1418" w:bottom="1304" w:left="1418" w:header="709" w:footer="624" w:gutter="0"/><w:titlePg/></w:sectPr>')[0])
hf = lambda t, s: f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:{t} xmlns:w="{W}">{s}</w:{t}>'.encode()
D["word/header1.xml"] = hf("hdr", '<w:p><w:pPr><w:pStyle w:val="Kepala"/></w:pPr><w:r><w:t>Laporan Hari %d, PR-03</w:t></w:r></w:p>' % HARI)
D["word/footer1.xml"] = hf("ftr", '<w:p><w:pPr><w:pStyle w:val="Kepala"/><w:jc w:val="center"/></w:pPr>' + fld("PAGE", "1") + "</w:p>")
rel = D["word/_rels/document.xml.rels"].decode(); D["word/_rels/document.xml.rels"] = rel.replace("</Relationships>", f'<Relationship Id="rIdH1" Type="{R_}/header" Target="header1.xml"/><Relationship Id="rIdF1" Type="{R_}/footer" Target="footer1.xml"/></Relationships>').encode()
ct = D["[Content_Types].xml"].decode(); m = "application/vnd.openxmlformats-officedocument.wordprocessingml."
D["[Content_Types].xml"] = ct.replace("</Types>", f'<Override PartName="/word/header1.xml" ContentType="{m}header+xml"/><Override PartName="/word/footer1.xml" ContentType="{m}footer+xml"/></Types>').encode()
D["docProps/core.xml"] = b'<?xml version="1.0" encoding="UTF-8"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Laporan Hari %d PR-03</dc:title><dc:creator>Davina Raisa Azahra</dc:creator><dc:language>id-ID</dc:language></cp:coreProperties>' % HARI
alt = {v: k for k, v in G.items()}; wp = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr"; judul = re.findall(r"Gambar \d+\. (.+)", isi)
for k, e in enumerate(doc.iter(wp)): e.set("descr", judul[k])
D["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True); D["word/styles.xml"] = etree.tostring(sty, xml_declaration=True, encoding="UTF-8", standalone=True)
with zipfile.ZipFile(f"final/LAPORAN_HARI{HARI}.docx", "w", zipfile.ZIP_DEFLATED) as o:
    for n in sorted(D, key=lambda n: n != "[Content_Types].xml"): o.writestr(n, D[n])
print(f"final/LAPORAN_HARI{HARI}.docx", len(G), "gambar", nt, "tabel", len(mutan), "mutan", nb, "notebook")

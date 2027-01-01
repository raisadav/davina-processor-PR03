#!/usr/bin/env python3
"""Bahan belajar Hari 3 sebagai HTML: resume, confidence check, lembar prediksi, dan kuncinya. Pemakaian: belajar.py FOLDER_HASIL
Angka contoh di resume dihitung ulang dengan model sebelum ditulis, dan sengaja berbeda dari soal di lembar prediksi."""
import html, pathlib, re, sys
A = pathlib.Path(__file__).resolve().parent.parent.parent; K = pathlib.Path(sys.argv[1]); K.mkdir(parents=True, exist_ok=True)
sys.path[:0] = [str(A / f"CH{n}/model") for n in (14, 13, 11)]
import arsitektur as ar, jadwal_mc as mc, jadwal_pl as pl
CSS = '''@page{size:A4;margin:15mm 16mm 16mm}*{box-sizing:border-box}body{font:10.8pt/1.5 "Segoe UI",Arial,sans-serif;color:#0f172a;margin:0}h1{font-size:22pt;line-height:1.2;margin:0 0 6px}h2{font-size:15.5pt;border-top:1.5px solid #cbd5e1;padding-top:12px;margin:22px 0 6px;break-after:avoid}h2 span{color:#1d4ed8;margin-right:9px}h3{font-size:12pt;margin:14px 0 4px;break-after:avoid}p{margin:6px 0}.sub{color:#475569;font-size:9.6pt}.inti{font-size:11.4pt}ul,ol{margin:6px 0;padding-left:20px}li{margin:4px 0}code{font:9.6pt Consolas,monospace;background:#f1f5f9;padding:0 3px;border-radius:3px;overflow-wrap:anywhere}table{border-collapse:collapse;width:100%;margin:8px 0}thead{display:table-header-group}tr{break-inside:avoid}th{text-align:left;background:#e8eefb;font-weight:600}th,td{padding:5px 8px;border:1px solid #cbd5e1;vertical-align:top}.awas{background:#fff7ed;border-left:0;padding:8px 12px;margin:10px 0;break-inside:avoid}.awas b:first-child{color:#c2410c}figure{margin:10px 0;text-align:center;break-inside:avoid}figure img{max-width:100%}figcaption{font-size:9.4pt;color:#475569}.baru{break-before:page}.c{text-align:center}.k{display:inline-block;width:15px;height:15px;border:1.4px solid #475569;border-radius:3px}.isi td{height:58px}.pipa td,.pipa th{text-align:center}'''
def kode(s): return re.sub(r"`([^`]+)`", r"<code>\1</code>", re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", html.escape(s, quote=False))))
def T(h, r, kelas="", lebar=()):
    g = "<colgroup>" + "".join(f'<col style="width:{w}%">' for w in lebar) + "</colgroup>" if lebar else ""
    return f'<table class="{kelas}">{g}<thead><tr>' + "".join(f"<th>{kode(x)}</th>" for x in h) + "</tr></thead>" + "".join("<tr>" + "".join(f"<td>{x if x.startswith('<') else kode(x)}</td>" for x in b) + "</tr>" for b in r) + "</table>"
P = lambda *s: "".join(f"<p>{kode(x)}</p>" for x in s)
L = lambda *s: "<ul>" + "".join(f"<li>{kode(x)}</li>" for x in s) + "</ul>"
awas = lambda s: f'<div class="awas"><b>Sering keliru.</b> {kode(s)}</div>'
gambar = lambda p, j, w: f'<figure><img src="{(A / p).as_uri()}" style="width:{w}%"><figcaption>{kode(j)}</figcaption></figure>'
bab = lambda n, j, *isi, baru=True: f'<section{" class=baru" if baru else ""}><h2><span>{n}</span>{j}</h2>{"".join(isi)}</section>'
def simpan(nama, judul, isi): (K / f"{nama}.html").write_text(f'<!doctype html><html lang="id"><meta charset="utf-8"><title>{judul}</title><style>{CSS}</style><body>{isi}</body></html>', encoding="utf-8")
md = lambda p: (A / p).read_text(encoding="utf-8")
def baris(t): return [[c.strip() for c in l.strip().strip("|").split(" | ")] if " | " in l else [] for l in t.splitlines() if re.match(r"^\| \d+ \|", l)]

# ---- angka contoh diperiksa model
def satu(asm, x={}, m={}, pc0=0): return ar.Program("x", asm, x, m, pc0=pc0).jalankan(0)
j, _ = satu("ebreak", pc0=0x30); assert j[0]["status"] == "DEFERRED" and j[0]["next"] == 0x30
j, k = satu("lbu x0, 1(x9)", {9: 0x300}); assert j[0]["baca"] == 1 and j[0]["next"] == 4 and k.x[0] == 0
j, k = satu("sh x2, 1(x9)", {9: 0x300, 2: 7}); assert j[0]["status"] == "ACCESS_MISALIGNED" and j[0]["next"] == 0 and not j[0]["tulis"]
j, _ = satu("jalr x1, 2(x9)", {9: 0x300}); assert j[0]["status"] == "TARGET_MISALIGNED"
j, _ = satu("add x1, x0, x0; add x1, x0, x0; add x1, x0, x0; add x1, x0, x0; sw x0, 0(x0)"); assert sum(len(mc.fase(h)) for h in j[:-1]) == 21 and 21 / 5 == 4.2
J = pl.jadwal(5); assert len(J) == 9 and [c for _, c in J] == [None] * 4 + [0, 1, 2, 3, 4]
q = ar.Program("raw", "addi x8, x0, 7; addi x9, x8, 2", {8: 50}); assert q.jalankan(0)[1].x[9] == 9 and pl.periksa_profil(q) and 50 + 2 == 52
pipa = [[str(s + 1)] + [f"I{v + 1}" if v is not None else "" for v in (a[t] for t in ("IF", "ID", "EX", "MEM", "WB"))] for s, (a, _) in enumerate(J)]
j, _ = satu("lw x1, 0(x0); lw x1, 0(x0); add x2, x0, x0; beq x0, x2, .+4"); assert sum(len(mc.fase(h)) for h in j[:-1]) == 18

B = [bab("Bab 11", "Satu siklus, satu instruksi", P("Prosesornya sekarang **utuh**: mengambil instruksi sendiri, menjalankannya, lalu pindah ke instruksi berikutnya. ALU, register, dan jalur memori tetap yang lama. Yang baru hanya dua blok: penyusun status dan penyusun commit."),
    gambar("CH11/diagram/inti.svg", "Kotak oranye adalah bagian baru", 86),
    P("Ingat satu kalimat: **satu izin untuk semua perubahan.** Kalau izinnya tidak ada, register, memori, dan PC diam."),
    T(["Instruksi", "Status", "Yang terjadi"], [["`ebreak` di `0x30`", "ditunda", "PC tetap `0x30`, tidak ada yang berubah"], ["`sh x2, 1(x9)`, x9 = `0x300`", "alamat data tidak rata", "memori tidak ditulis, PC tetap"], ["`jalr x1, 2(x9)`, x9 = `0x300`", "target tidak rata", "x1 tidak ditulis, PC tetap"], ["`lbu x0, 1(x9)`, x9 = `0x300`", "diterima", "memori dibaca, hasilnya dibuang, PC + 4"]]),
    L("**Lengkap** artinya 37 instruksi bisa dijalankan. FENCE, ECALL, dan EBREAK masih ditunda.", "**Berhenti bukan trap.** Trap menyimpan alamat dan sebab, lalu pindah ke program penangan. Itu Bab 25.", "**Selama reset** tidak ada yang boleh berubah, walaupun instruksi pertama sudah terbaca.", "**Jejak** adalah catatan per instruksi. Yang dicari adalah perbedaan **pertama**, karena yang sesudahnya sering hanya akibat."),
    awas("Mengira isi akhir register yang benar berarti prosesornya benar. Kesalahan di tengah bisa tertutup instruksi berikutnya.")),
  bab("Bab 12", "Dokumen: siapa yang menentukan?", P("Dokumen teknik punya peran. Ada yang **menentukan**, ada yang hanya **melaporkan**."),
    T(["Lapis", "Pertanyaannya", "Contoh"], [["1 Aturan luar", "Apa yang wajib?", "manual RISC-V"], ["2 Keputusan proyek", "Apa yang kita putuskan?", "HDS, catatan keputusan"], ["3 Model acuan", "Hasil apa yang seharusnya?", "model Python"], ["4 Implementasi", "Bagaimana dibuat?", "RTL"], ["5 Bukti", "Apa yang terjadi?", "log, gelombang"]]),
    P("**Kalau dua dokumen bertentangan:**"), "<ol>" + "".join(f"<li>{kode(x)}</li>" for x in ("Tulis kedua pernyataannya, lengkap dengan sumbernya.", "Cek revisinya. Kalau tidak tertulis, sebut \"tidak diketahui\".", "Lihat siapa yang berwenang.", "Ubah hanya dokumen yang keliru.")) + "</ol>",
    P("**Kebutuhan menjadi kewajiban.** \"Reset harus aman\" belum bisa diuji. \"Selama reset, memori tidak boleh ditulis\" bisa diuji."),
    P("**Klaim sebatas bukti.** Coverage menunjukkan sebuah keadaan pernah terjadi. Coverage tidak menunjukkan hasilnya benar."),
    awas("Mengubah RTL supaya ujinya lulus. Ujinya sendiri bisa salah.")),
  bab("Bab 13", "Multi-cycle: dikerjakan bertahap", P("Satu instruksi dipecah menjadi beberapa langkah pendek. Arti instruksinya tidak berubah."),
    gambar("CH13/diagram/fsm_fase.svg", "Semua perubahan hanya terjadi di COMMIT", 78),
    T(["Jenis", "Langkah", "Siklus"], [["hitungan, branch, jump", "F D X C", "4"], ["load, store", "F D X M C", "5"], ["sudah pasti ditolak", "F D C", "3"]]),
    L("**Register sementara** seperti kertas buram: menyimpan hasil setengah jadi. Program tidak bisa membacanya.", "**Store menunggu COMMIT**, walaupun alamatnya sudah siap di MEMORY, karena izinnya belum pasti.", "**CPI** = jumlah siklus dibagi jumlah instruksi. Empat ALU dan satu store: 4 x 4 + 5 = 21 siklus, CPI 21 / 5 = 4,2.", "**Dua pemeriksa:** satu untuk hasil, satu untuk waktu. Store yang menulis terlalu cepat bisa memberi hasil akhir yang benar."),
    awas("Menyimpulkan CPI besar berarti lambat. Waktu = jumlah instruksi x CPI x panjang siklus, dan panjang siklusnya belum diukur.")),
  bab("Bab 14", "Pipeline: ban berjalan", P("Lima instruksi dikerjakan bersamaan di lima tahap. Setiap instruksi tetap butuh lima siklus, tetapi begitu pipa penuh, satu instruksi selesai tiap siklus."),
    T(["Siklus", "IF", "ID", "EX", "MEM", "WB"], pipa, "pipa"), P("Lima instruksi selesai dalam 9 siklus. Rumusnya **N + 4**. Instruksi ke-k selesai di siklus **k + 4**."),
    L("**Label paket.** Nomor register tujuan (`rd`) ikut berjalan bersama hasilnya. Kalau tertukar, angkanya benar, tetapi masuk ke register yang salah.", "**Valid** menandai apakah sebuah tahap berisi. Kalau valid = 0, angka di kawatnya tidak berarti apa-apa.", "**Empat pemilik:** identitas (rd), nilai (ALU atau memori), wewenang (gerbang commit), dan tempat simpan (register file)."),
    P("**Batasnya.** x8 = 50, lalu `addi x8, x0, 7` dan `addi x9, x8, 2`. Seharusnya x9 = 9. Pipeline ini memberi 52, karena x8 yang baru belum sempat ditulis. Itu hazard, dan obatnya di Bab 15."),
    awas("Mengatakan pipeline ini siap menjalankan program biasa. Belum. Ia hanya benar untuk program bebas hazard."))]
gerbang = bab("Gambaran besar", "Bedanya tiga prosesor", gambar("CH14/diagram/tiga_inti.svg", "Oranye: hasilnya menjadi resmi", 88),
    T(["", "Single-cycle", "Multi-cycle", "Pipeline"], [["Siklus per instruksi", "1", "3 sampai 5", "mendekati 1 bila programnya panjang"], ["Dikerjakan bersamaan", "1", "1", "sampai 5"], ["Hasil resmi di", "akhir siklus", "COMMIT", "WB"], ["Yang dijaga", "satu izin", "nilai sementara", "pasangan nilai dan rd"], ["Hasil akhirnya", "sama", "sama", "sama, untuk program bebas hazard"]]),
    P("Kalimat untuk diingat: **artinya sama, waktunya berbeda.** Jumlah siklus bukan kecepatan."), baru=False)
Q = [("`ecall` di PC `0x60`. Berapa PC sesudahnya?", "Tetap `0x60`. Statusnya ditunda."), ("Apa bedanya berhenti di tempat dan trap?", "Trap menyimpan alamat dan sebab, lalu pindah ke penangan. Berhenti tidak."), ("Kenapa yang dicari perbedaan pertama?", "Perbedaan sesudahnya sering hanya akibat dari yang pertama."),
     ("Log uji termasuk lapis berapa?", "Lapis 5, bukti."), ("Sebuah dokumen tidak menyebut revisi. Apakah ia yang terbaru?", "Tidak diketahui. Jangan ditebak."), ("Ubah \"instruksi asing harus aman\" menjadi kewajiban yang bisa diuji.", "Contoh: kata yang tidak sah tidak boleh mengubah register, memori, atau PC."),
     ("Dua load, satu ALU, satu branch di multi-cycle. Berapa siklus?", "5 + 5 + 4 + 4 = 18."), ("Di langkah apa register ditulis?", "COMMIT, tidak pernah lebih awal."), ("Kenapa hasil ALU harus disimpan di register sementara?", "Karena dipakai di langkah berikutnya, ketika ALU mungkin sudah tidak menghitung hal yang sama."),
     ("Lima belas instruksi bebas hazard di pipeline. Berapa siklus?", "15 + 4 = 19."), ("Instruksi ke-6 selesai di siklus berapa?", "6 + 4 = 10."), ("Kenapa `rd` harus dibawa sampai WB?", "Karena decoder sudah mengerjakan instruksi lain ketika hasilnya siap.")]
assert len(pl.jadwal(15)) == 19 and next(i + 1 for i, (_, c) in enumerate(pl.jadwal(15)) if c == 5) == 10
ol = lambda n: "<ol>" + "".join(f"<li>{kode(x[n])}</li>" for x in Q) + "</ol>"
simpan("Resume_Hari3_Bab11-14", "Resume Hari 3", '<h1>Resume Hari 3: satu hasil, tiga cara</h1><p class="sub">Bab 11 sampai 14, Processor Design. Bahan belajar Davina Raisa Azahra, disusun dengan bantuan AI. 1 Januari 2027.</p>'
    + '<p class="inti">' + kode("Hari 2 menjalankan program kecil. Hari 3 membuat prosesornya **utuh**, lalu mengubah cara kerjanya tanpa mengubah hasilnya.") + "</p>" + P("**Cara memakai:** baca satu bab, tutup, lalu jelaskan dengan suara keras. Sesudah itu kerjakan soal cepat di halaman akhir, baru lembar prediksi.")
    + T(["Kata", "Artinya"], [["Siklus", "jarak antara dua tepi naik clock"], ["Commit", "hasil menjadi resmi: register, memori, atau PC berubah"], ["Jejak", "catatan satu baris untuk setiap instruksi"], ["Mutan", "kesalahan yang sengaja disisipkan untuk menguji pengujinya"], ["Hazard", "instruksi membutuhkan sesuatu yang belum siap"]], lebar=(22, 78)) + gerbang + "".join(B)
    + f'<section class="baru"><h2>Soal cepat</h2>{P("Kerjakan di kertas. Jawabannya di halaman berikutnya.")}{ol(0)}</section><section class="baru"><h2>Jawaban</h2>{ol(1)}{P("**Kalau salah:** nomor 1 sampai 3 ulangi Bab 11, 4 sampai 6 Bab 12, 7 sampai 9 Bab 13, 10 sampai 12 Bab 14.")}</section>')

J_ = {11: "Single-cycle lengkap", 13: "Multi-cycle", 14: "Pipeline lima tahap"}; n = 0; o = ""
for b, j in J_.items():
    r = baris(md(f"CH{b}/CONFIDENCE_CHECK.md")); n += len(r); o += bab(f"Bab {b}", j, T(["No", "Saya bisa...", "Jawaban", "Bisa"], [[x[0], x[1], x[2], '<div class="c"><span class="k"></span></div>'] for x in r], lebar=(6, 37, 48, 9)), baru=b != 11)
assert n == 45
simpan("Confidence_Check_Hari3", "Confidence check Hari 3", f"<h1>Confidence check Hari 3</h1>{P(f'{n} pernyataan dari Bab 11, 13, dan 14, diparafrase dari buku. Bab 12 memang tidak punya confidence check. Jawabannya disusun dengan bantuan AI sebagai bahan belajar Davina Raisa Azahra.')}<ol><li>Tutup kolom <b>Jawaban</b> dengan kertas.</li><li>Baca kolom <b>Saya bisa...</b>, lalu jelaskan dengan suara keras.</li><li>Buka jawabannya. Kalau intinya sama, beri centang.</li></ol>{P('Semua kotak masih kosong karena hanya kamu yang bisa mengisinya.')}{o}")
r = baris(md("LEMBAR_PREDIKSI_HARI3.md").split("## Demonstrasi")[0]); assert len(r) == 16; o = ""
for b, j in {"11": "single-cycle", "12": "dokumen", "13": "multi-cycle", "14": "pipeline"}.items(): o += f"<h2><span>Bab {b}</span>{j}</h2>" + T(["No", "Soal", "Jawaban dan alasan"], [[x[0], x[2], ""] for x in r if x[1] == b], "isi", (6, 44, 50))
d = baris(md("LEMBAR_PREDIKSI_HARI3.md").split("## Demonstrasi")[1])
simpan("Lembar_Prediksi_Hari3", "Lembar prediksi Hari 3", "<h1>Lembar prediksi Hari 3</h1>" + P("Nama: Davina Raisa Azahra. Tanggal: . . . . . . . . . . . .", "**Aturan.** Kerjakan dengan tulisan tangan, tanpa AI dan tanpa catatan. Tulis jawaban dan alasan singkat. Kalau tidak tahu, tulis \"tidak tahu\". Yang salah jangan dihapus.", "Di belakang setiap jawaban, tulis \"sendiri\" atau \"dibantu\", sesuai kenyataan.") + o + "<section class=baru><h2>Demonstrasi tanpa AI</h2>" + P("Latihan untuk dikerjakan di depan pembimbing.") + T(["No", "Yang dikerjakan", "Tanda berhasil"], d, lebar=(6, 54, 40)) + "</section>")
r = baris(md("LEMBAR_PREDIKSI_HARI3_KUNCI.md")); assert len(r) == 16
simpan("Kunci_Lembar_Prediksi_Hari3", "Kunci lembar prediksi Hari 3", "<h1>Kunci lembar prediksi Hari 3</h1>" + P("**Buka sesudah lembarnya diisi.** Disusun dengan bantuan AI; angkanya dihitung ulang dengan model.") + T(["No", "Jawaban", "Alasan"], r, lebar=(6, 47, 47)))
print("4 berkas HTML ->", K)

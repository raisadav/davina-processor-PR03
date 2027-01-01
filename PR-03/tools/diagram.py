#!/usr/bin/env python3
"""Diagram logika Bab 0-14. Jalankan di container dari akar PR-03.

CHxx/diagram/*.svg        : diagram konsep, sumbernya teks DOT di berkas ini
CHxx/diagram/rtl/*.svg    : rangkaian tiap modul, dibuat Yosys langsung dari RTL
"""
import glob, os, re, subprocess, sys

def d(isi, arah="LR"):
    return ('digraph{rankdir=%s;nodesep=.28;ranksep=.42;node[shape=box,style="filled,rounded",fillcolor="#EAF1FB",color="#2F5597",'
            'fontname="Liberation Sans",fontsize=14];edge[fontname="Liberation Sans",fontsize=12,color="#444444",arrowsize=.7];%s}' % (arah, isi))
def port(*n):   # masukan dan keluaran
    return "".join('%s[label="%s",shape=plaintext,style="",fillcolor=none];' % (re.sub(r"\W", "_", x.split("|")[0]), x.split("|")[-1]) for x in n)
REG = ',shape=box,style="filled",fillcolor="#FFF2CC",color="#B8860B"'
MUX = ',shape=trapezium,orientation=270,style="filled",fillcolor="#E8F3E6",color="#4C8C3F"'

G = {
"CH00/diagram/and_gate": d(port("a|a_i","b|b_i","y|y_o") + 'g[label="AND"];a->g;b->g;g->y;'),
"CH01/diagram/logic_unit": d(port("a|a_i","b|b_i") + "".join(
    port(f"{n}_o") + f'g_{n}[label="{t}"];a->g_{n};' + ("" if n == "not_a" else f"b->g_{n};") + f"g_{n}->{n}_o;"
    for n, t in [("and","AND"),("or","OR"),("xor","XOR"),("not_a","NOT"),("nand","NAND"),("nor","NOR"),("xnor","XNOR")])),
"CH01/diagram/mask_unit32": d(port("a|a_i [31:0]","b|b_i [31:0]","op|op_i [1:0]","r|result_o [31:0]") +
    'g0[label="AND, 32 bit"];g1[label="OR, 32 bit"];g2[label="XOR, 32 bit"];g3[label="NOT, 32 bit"];m[label="mux 4"%s];' % MUX +
    'a->g0;b->g0;a->g1;b->g1;a->g2;b->g2;a->g3;g0->m[label="00"];g1->m[label="01"];g2->m[label="10"];g3->m[label="11"];op->m[style=dashed,label="pilih"];m->r;'),
"CH02/diagram/field_router": d(port("s1|rs1_i","s2|rs2_i","rd|rd_i","sel|sel_i","f|field_o","h|onehot_o [31:0]","i|illegal_o") +
    'm[label="mux 3"%s];c[label="sel_i = 3?"];n[label="NOT"];x[label="decoder 5 ke 32"];' % MUX +
    's1->m[label="00"];s2->m[label="01"];rd->m[label="10"];sel->m[style=dashed];sel->c;c->i;c->n;n->x[label="enable",style=dashed];m->x[label="5 bit"];m->f;x->h;'),
"CH02/diagram/lib2_top": d(port("a|d0_i [31:0]","b|d1_i [31:0]","s|sel_i","i|index_i [1:0]","e|enable_i","y|y_o [31:0]","h|onehot_o [3:0]","q|eq_o, lt_o, gt_o") +
    'm[label="mux 2"%s];k[label="comparator\\nunsigned"];x[label="decoder 2 ke 4"];a->m[label="0"];b->m[label="1"];s->m[style=dashed];m->y;a->k;b->k;k->q;i->x;e->x[style=dashed];x->h;' % MUX),
"CH03/diagram/reg_en": d(port("d|d_i","e|enable_i","r|reset_i","c|clk_i","q|q_o") +
    'm1[label="mux enable\n1: d_i, 0: q_o lama"%s];m2[label="mux reset\n1: nol, 0: data"%s];f[label="flip-flop\\ntepi naik"%s];z[label="0",shape=plaintext,style=""];' % (MUX, MUX, REG) +
    'd->m1;f->m1[constraint=false];e->m1[style=dashed];m1->m2;z->m2;r->m2[style=dashed];m2->f;c->f[style=dotted];f->q;'),
"CH03/diagram/sync2": d(port("a|async_i","c|clk_i","s|sync_o") + 'f1[label="meta_q"%s];f2[label="sync_o"%s];a->f1->f2->s;c->f1[style=dotted];c->f2[style=dotted];' % (REG, REG)),
"CH03/diagram/fsm_umum": d(port("i|start_i, load_complete_i,\\nexecute_complete_i","c|clk_i, reset_i","o|load_enable_o,\\nexecute_enable_o, done_o") +
    'n[label="logika state berikutnya"];f[label="state_q, 3 bit"%s];k[label="logika keluaran\\n(hanya dari state)"];i->n;n->f[label="state_d"];f->n[constraint=false,label="state_q"];c->f[style=dotted];f->k->o;' % REG),
"CH03/diagram/fsm_sequencer": d('node[shape=ellipse];IDLE->LOAD[label="start_i"];LOAD->EXECUTE[label="load_complete_i"];EXECUTE->DONE[label="execute_complete_i"];DONE->IDLE[label="selalu"];X[label="kode 4 sampai 7",style=dashed];X->IDLE[label="pemulihan",style=dashed];'),
"CH04/diagram/full_adder": d(port("a|a_i","b|b_i","ci|carry_i","s|sum_o","co|carry_o") +
    'x[label="XOR 3 masukan"];g1[label="AND"];g2[label="AND"];g3[label="AND"];o[label="OR"];a->x;b->x;ci->x;x->s;a->g1;b->g1;a->g2;ci->g2;b->g3;ci->g3;g1->o;g2->o;g3->o;o->co;'),
"CH04/diagram/ripple_adder": d(port("c0|carry_i","c4|carry_o") + "".join(f'f{i}[label="full adder {i}"];' + port(f"i{i}|a[{i}], b[{i}]", f"s{i}|sum[{i}]") + f"i{i}->f{i};f{i}->s{i};" for i in range(4)) +
    'c0->f0;f0->f1[label="carry 1"];f1->f2[label="carry 2"];f2->f3[label="carry 3"];f3->c4;'),
"CH04/diagram/alu": d(port("a|a_i [31:0]","b|b_i [31:0]","op|operation_i [3:0]","r|result_o [31:0]","zn|zero_o, negative_o","cv|carry_o, overflow_o\\n(hanya ADD, SUB)","il|illegal_o") +
    'x[label="XOR dengan subtract"];p[label="penjumlah 33 bit"];l[label="AND, OR, XOR"];s[label="SLL, SRL, SRA\\njarak b[4:0]"];k[label="SLT, SLTU"];m[label="mux hasil"%s];z[label="uji nol, bit 31"];d[label="decode operasi"];' % MUX +
    'b->x->p;a->p;a->l;b->l;a->s;b->s;a->k;b->k;p->m[label="0, 1"];l->m[label="2 sampai 4"];s->m[label="5 sampai 7"];k->m[label="8, 9"];op->d;d->m[style=dashed];d->x[style=dashed,label="subtract"];d->il;p->cv;m->r;m->z->zn;'),
"CH05/diagram/regfile": d(port("wa|waddr_i [4:0]","we|we_i","wd|wdata_i [31:0]","c|clk_i","r1|raddr1_i [4:0]","r2|raddr2_i [4:0]","o1|rdata1_o","o2|rdata2_o") +
    'g[label="we_i dan waddr_i bukan 0"];b[label="32 register x 32 bit\\ntulis di tepi naik"%s];m1[label="port baca 1"%s];m2[label="port baca 2"%s];z1[label="0 jika alamat 0"];z2[label="0 jika alamat 0"];' % (REG, MUX, MUX) +
    'wa->g;we->g;g->b[style=dashed,label="tulis"];wd->b;c->b[style=dotted];b->m1->z1->o1;b->m2->z2->o2;r1->m1[style=dashed];r2->m2[style=dashed];'),
"CH05/diagram/rf_alu_slice": d(port("a|rs1_addr_i, rs2_addr_i","w|rf_we_i, rf_waddr_i,\\nrf_wdata_i (testbench)","op|operation_i","r|result_o dan status") +
    'f[label="register file"%s];u[label="ALU"];a->f;w->f;f->u[label="rs1_data"];f->u[label="rs2_data"];op->u[style=dashed];u->r;' % REG),
"CH06/diagram/decode_rf_alu": d(port("i|instruction_i [31:0]","w|port tulis\\n(testbench)","rd|rd_o\\n(metadata saja)","r|result_o dan status","v|valid, illegal") +
    'x[label="pengekstrak field"];k[label="decode ALU"];f[label="register file"%s];u[label="ALU"];i->x;x->k[label="opcode, funct3, funct7"];x->f[label="rs1, rs2"];x->rd;k->v;k->u[label="kode ALU",style=dashed];w->f;f->u[label="a, b"];u->r;' % REG),
"CH06/diagram/imm_gen": d(port("i|instruction_i [31:0]","s|imm_kind_i","o|imm_o [31:0]","e|illegal_kind_o") + 'm[label="mux jenis"%s];' % MUX +
    "".join(f'{n}[label="{t}"];i->{n}->m;' for n, t in [("I","I: [31:20]"),("S","S: [31:25], [11:7]"),("B","B: [31], [7], [30:25], [11:8], 0"),("U","U: [31:12], 12 nol"),("J","J: [31], [19:12], [20], [30:21], 0")]) + 's->m[style=dashed];m->o;m->e;'),
"CH07/diagram/next_pc": d(port("p|pc_o","r|rs1_i, rs2_i","i|imm_i","n|next_pc_o","l|link_o","s|misaligned_o, illegal_o") +
    'a[label="PC + 4"];t[label="PC + imm\n(branch, JAL)"];j[label="rs1 + imm\nbit 0 dinolkan (JALR)"];k[label="pembanding cabang\nenam relasi"];m[label="mux next PC"%s];c[label="cek alamat rata"];' % MUX +
    'p->a;p->t;i->t;r->j;i->j;r->k;a->m[label="bawaan"];t->m;j->m;k->m[style=dashed,label="diambil"];a->l;m->n;m->c->s;'),
"CH07/diagram/pc_loop": d(port("w|instruction_i","c|clk_i, rst_ni") +
    'q[label="PC"%s];f[label="field, kelas, immediate"];g[label="register file"%s];a[label="alur kontrol"];m[label="tahan bila ilegal\natau misaligned"%s];w->f;f->g[label="rs1, rs2"];f->a[label="imm, kelas"];g->a;q->a[label="pc_o"];a->m[label="next PC"];q->m[label="PC lama"];m->q[constraint=false];c->q[style=dotted];' % (REG, REG, MUX)),
"CH09/diagram/kontrol": d(port("w|instruction_i") +
    'f[label="field Bab 6"];d[label="decode ALU Bab 6"];k[label="unit kontrol Bab 9\nsatu tabel per kelas"];i[label="immediate Bab 6"];p[label="datapath Bab 8"];a[label="alur kontrol Bab 7"];c[label="commit?\nsupported, tidak ilegal,\ntarget rata"];s[label="PC dan register"%s];w->f->d->k;f->k[label="opcode, funct3"];k->i[label="jenis imm",style=dashed];k->p[label="selector, operasi, rf_we",style=dashed];k->a[label="branch, jal, jalr",style=dashed];i->p;i->a;k->c[label="status",style=dashed];a->c;p->s;a->s;c->s[style=dashed,label="izin"];' % REG),
"CH09/diagram/status": d('q0[label="opcode dikenal?"];q1[label="funct3 dan funct7 sah?"];q2[label="jalurnya sudah ada?"];S[label="supported\nboleh commit",fillcolor="#E8F3E6",color="#4C8C3F"];D[label="deferred\nsah, belum ada jalur,\ntidak commit",fillcolor="#FFF2CC",color="#B8860B"];I[label="illegal\ntidak commit",fillcolor="#FBE5E1",color="#B03A2E"];q0->I[label="tidak"];q0->q2[label="ya"];q2->D[label="belum"];q2->q1[label="ya"];q1->I[label="tidak"];q1->S[label="ya"];'),
"CH10/diagram/jalur_memori": d(port("r|rs1, imm","d|rs2_data","m|port memori\naddr, read, write,\nwdata, wstrb","q|mem_rdata_i") +
    'e[label="ALU ADD\nalamat efektif"];p[label="cek rata dan\npermintaan"];s[label="unit store\ngeser data, strobe"];l[label="unit load\nambil byte, perluas"];w[label="mux commit\ntahap kedua"%s];b[label="writeback Bab 8\n(ALU, PC+4, imm)"];g[label="register file"%s];r->e->p->m;d->s->m;e->s[label="offset",style=dashed];e->l[label="offset",style=dashed];q->l->w[label="load"];b->w[label="selain load"];w->g;p->w[label="diterima",style=dashed];' % (MUX, REG)),
"CH10/diagram/jalur_byte": 'digraph{rankdir=LR;node[shape=plaintext,fontname="Liberation Sans",fontsize=14];t[label=<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="8"><TR><TD BGCOLOR="#EEEEEE">alamat</TD><TD>0x2003</TD><TD>0x2002</TD><TD>0x2001</TD><TD>0x2000</TD></TR><TR><TD BGCOLOR="#EEEEEE">bit word</TD><TD>[31:24]</TD><TD>[23:16]</TD><TD>[15:8]</TD><TD>[7:0]</TD></TR><TR><TD BGCOLOR="#EEEEEE">isi A1B2C3D4</TD><TD BGCOLOR="#EAF1FB">A1</TD><TD BGCOLOR="#EAF1FB">B2</TD><TD BGCOLOR="#EAF1FB">C3</TD><TD BGCOLOR="#EAF1FB">D4</TD></TR><TR><TD BGCOLOR="#EEEEEE">strobe SB</TD><TD>1000</TD><TD>0100</TD><TD>0010</TD><TD>0001</TD></TR><TR><TD BGCOLOR="#EEEEEE">strobe SH</TD><TD COLSPAN="2">1100</TD><TD COLSPAN="2">0011</TD></TR><TR><TD BGCOLOR="#EEEEEE">strobe SW</TD><TD COLSPAN="4">1111</TD></TR></TABLE>>];}',
"CH11/diagram/inti": d('node[fontsize=16,margin=".14,.08"];edge[fontsize=13];nodesep=.35;ranksep=.34;' + port("w|memori instruksi","m|memori data") +
    'q[label="PC (Bab 7)"%s];f[label="field, immediate, kontrol\n(Bab 6, 9, 10)"];g[label="register file\n(Bab 5)"%s];a[label="datapath dan ALU\n(Bab 4, 8)"];c[label="alur kontrol\n(Bab 7)"];p[label="jalur memori\n(Bab 10)"];s[label="penyusun status (Bab 11)",fillcolor="#FFE6CC",color="#C55A11"];k[label="penyusun commit (Bab 11)",fillcolor="#FFE6CC",color="#C55A11"];'
    '{rank=same;q;w;f}{rank=same;c;a;p;m}q->w[label="alamat"];w->f[label="instruksi"];f->g[label="rs1, rs2"];f->a[label="selector",style=dashed];g->c;g->a;c->a[style=invis];a->p[label="alamat"];p->m;c->s[label="target rata?",style=dashed];f->s[label="status",style=dashed];p->s[label="alamat rata?",style=dashed];s->k[label="boleh?"];z[label="register, memori, dan PC\nboleh berubah",shape=plaintext,style="",fillcolor=none];{rank=same;k;z}k->z[label="izin",color="#C55A11"];' % (REG, REG), "TB"),
"CH13/diagram/fsm_fase": d('node[shape=ellipse];F[label="FETCH"];D[label="DECODE"];X[label="EXECUTE"];M[label="MEMORY"];C[label="COMMIT\nsatu-satunya\ntempat efek",fillcolor="#FFE6CC",color="#C55A11"];Z[label="kode 5, 6, 7",style="filled,dashed",fillcolor="#FBE5E1",color="#B03A2E"];F->D;D->X[label="didukung"];D->C[label="sudah pasti ditolak"];X->M[label="load, store"];X->C[label="lainnya"];M->C[label="data siap"];C->F[label="instruksi berikutnya",constraint=false];Z->C[label="lapor illegal",style=dashed];'),
"CH13/diagram/register_sementara": d('ranksep=.22;node[margin=".09,.07"];' + port("w|memori\\ninstruksi","m|memori\\ndata","s|PC,\\nregister,\\nmemori") +
    'i[label="FETCH\ninstr_q\ninstr_pc_q"%s];o[label="DECODE\na_q, b_q\nimm_q"%s];e[label="EXECUTE\nexec_q\ncond_q\nnext_pc_q"%s];r[label="MEMORY\nmdr_q"%s];c[label="COMMIT\ngerbang\ncommit",fillcolor="#FFE6CC",color="#C55A11"];w->i->o->e->m->r->c;e->c;c->s[color="#C55A11"];' % (REG, REG, REG, REG)),
"CH14/diagram/pipa": d('ranksep=.14;node[margin=".08,.06"];edge[arrowsize=.6];IF;ID;EX;MEM;WB[label="WB\ncommit",fillcolor="#FFE6CC",color="#C55A11"];a[label="IF/ID\nvalid\npc, insn"%s];b[label="ID/EX\nvalid\noperand\nrd"%s];c[label="EX/MEM\nvalid\nhasil\nrd"%s];e[label="MEM/WB\nvalid\ndata\nrd"%s];s[label="register,\nmemori",shape=plaintext,style="",fillcolor=none];IF->a->ID->b->EX->c->MEM->e->WB->s;IF,ID,EX,MEM[width=.5];' % (REG, REG, REG, REG)),
"CH14/diagram/tiga_inti": None,
}
def garis_waktu():
    """Tiga instruksi ALU yang sama di tiga organisasi: kotak oranye adalah siklus commit."""
    W = {"F": "#EAF1FB", "D": "#EAF1FB", "X": "#EAF1FB", "C": "#F8CBAD", "S": "#F8CBAD", "IF": "#EAF1FB", "ID": "#EAF1FB", "EX": "#EAF1FB", "MEM": "#EAF1FB", "WB": "#F8CBAD"}
    sel = lambda t: f'<TD WIDTH="44" BGCOLOR="{W.get(t, "#FFFFFF")}">{t or " "}</TD>'
    b = ['<TR><TD COLSPAN="2" BGCOLOR="#EEEEEE">siklus</TD>' + "".join(f'<TD BGCOLOR="#EEEEEE">{c}</TD>' for c in range(1, 13)) + "</TR>"]
    for nama, awal, isi in (("single-cycle", lambda k: k, ["S"]), ("multi-cycle", lambda k: 4 * k, list("FDXC")), ("pipeline", lambda k: k, ["IF", "ID", "EX", "MEM", "WB"])):
        for k in range(3):
            r = [""] * 12
            for j, x in enumerate(isi): r[awal(k) + j] = x
            b.append("<TR>" + (f'<TD ROWSPAN="3" BGCOLOR="#EEEEEE">{nama}</TD>' if k == 0 else "") + f"<TD>I{k + 1}</TD>" + "".join(sel(x) for x in r) + "</TR>")
    return 'digraph{node[shape=plaintext,fontname="Liberation Sans",fontsize=14];t[label=<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="7">' + "".join(b) + "</TABLE>>];}"
G["CH14/diagram/tiga_inti"] = garis_waktu()
for nama, dot in G.items():
    os.makedirs(os.path.dirname(nama), exist_ok=True)
    subprocess.run(["dot", "-Tsvg", "-o", nama + ".svg"], input=dot, text=True, check=True)

# datapath Bab 8 digambar dengan koordinat supaya jalurnya tegak lurus dan mudah diikuti
def datapath():
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" font-family="Liberation Sans,Arial" font-size="15"><defs><marker id="p" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0,0L9,4L0,8z" fill="#444"/></marker></defs><rect width="960" height="420" fill="#fff"/>']
    def kotak(x, y, w, h, s, isi="#EAF1FB", tepi="#2F5597"):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{isi}" stroke="{tepi}"/>')
        b = s.split("|"); o.extend(f'<text x="{x + w / 2}" y="{y + h / 2 + 5 + 19 * (k - (len(b) - 1) / 2)}" text-anchor="middle">{z}</text>' for k, z in enumerate(b))
    def mux(x, y, h, s): o.append(f'<path d="M{x},{y}l34,18v{h - 36}l-34,18z" fill="#E8F3E6" stroke="#4C8C3F"/>'); teks(x + 17, y + h / 2 + 5, s, "middle")
    def teks(x, y, s, a="start", c="#111"): o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}">{s}</text>')
    def jalur(q, putus=""): o.append(f'<path d="{q}" fill="none" stroke="#444" stroke-width="1.4" marker-end="url(#p)"{putus}/>')
    K = ' stroke-dasharray="5 4"'
    kotak(150, 110, 130, 150, "register file|32 x 32 bit", "#FFF2CC", "#B8860B"); mux(410, 60, 100, "A"); mux(410, 190, 100, "B"); kotak(540, 110, 90, 130, "ALU"); kotak(540, 20, 90, 44, "PC + 4"); mux(750, 70, 210, "WB")
    teks(10, 46, "pc_i"); jalur("M48,41H540"); jalur("M340,41V85H408"); teks(392, 80, "1", "end")
    jalur("M280,135H408"); teks(290, 129, "rs1_data"); teks(392, 129, "0", "end"); jalur("M280,215H408"); teks(290, 209, "rs2_data"); teks(392, 209, "0", "end")
    teks(10, 346, "imm_i"); jalur("M55,341H700V255H748"); jalur("M340,341V265H408"); teks(392, 260, "1", "end"); teks(735, 250, "2", "end")
    jalur("M444,110H490V140H538"); jalur("M444,240H490V210H538"); jalur("M630,175H748"); teks(640, 169, "alu_result"); teks(740, 169, "0", "end"); jalur("M630,41H700V95H748"); teks(735, 90, "1", "end")
    jalur("M784,175H850V392H175V262"); teks(800, 168, "wb_data"); teks(10, 178, "rs1, rs2, rd"); jalur("M100,173H148")
    for x, y, s in ((427, 151, "a_sel"), (427, 281, "b_sel"), (767, 271, "wb_sel")): jalur(f"M{x},{y + 32}V{y + 2}", K); teks(x + 6, y + 28, s)
    jalur("M245,300V262", K); teks(251, 297, "rf_we dan"); teks(251, 315, "tidak ilegal"); o.append("</svg>"); return "\n".join(o)
os.makedirs("CH08/diagram", exist_ok=True); open("CH08/diagram/datapath.svg", "w", encoding="utf-8", newline="\n").write(datapath())

# Modul Bab 14 memakai package dan struct, jadi dibaca slang; bab lain memakai pembaca bawaan Yosys.
MODUL = {f: m[1] for f in sorted(glob.glob("CH[01][0-9]/rtl/*.sv")) if (m := re.search(r"^module\s+(\w+)", open(f).read(), re.M))}
SLANG = [f for f in MODUL if f.startswith("CH14/")]; PKG = glob.glob("CH14/rtl/*_pkg.sv")
def gambar(daftar, baca, plugin=()):
    ys = []
    for f in daftar:
        m = MODUL[f]; o = f.split("/")[0] + "/diagram/rtl"; os.makedirs(o, exist_ok=True)
        ys += ["design -reset", baca(m), f"hierarchy -top {m}", "proc", "opt", f"show -format svg -viewer none -prefix {o}/{m} {m}"]
    return subprocess.Popen(["yosys", "-q", *plugin, "-p", "; ".join(ys)], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
biasa = [f for f in MODUL if f not in SLANG]; semua = " ".join(biasa)
P = [gambar(biasa[k::2], lambda m: f"read_verilog -sv {semua}") for k in (0, 1)] + [gambar(SLANG, lambda m: f"read_slang {' '.join(PKG + biasa + SLANG)} --top {m} --keep-hierarchy", ("-m", "slang"))]
galat = "".join(p.communicate()[1][-600:] for p in P)
for s in glob.glob("CH[01][0-9]/diagram/rtl/*.dot"): os.remove(s)
ada = sum(os.path.exists(f"{f.split('/')[0]}/diagram/rtl/{m}.svg") for f, m in MODUL.items()); print(galat, f"{len(G) + 1} diagram konsep, {ada}/{len(MODUL)} rangkaian dari RTL")
sys.exit(any(p.returncode for p in P) or ada != len(MODUL))

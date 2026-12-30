#!/usr/bin/env python3
"""Diagram logika Bab 0-6. Jalankan di container dari akar PR-03.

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
}
for nama, dot in G.items():
    os.makedirs(os.path.dirname(nama), exist_ok=True)
    subprocess.run(["dot", "-Tsvg", "-o", nama + ".svg"], input=dot, text=True, check=True)

rtl = sorted(glob.glob("CH0[0-6]/rtl/*.sv")); ys = ["read_verilog -sv " + " ".join(rtl), "design -save semua"]; n = 0
for f in rtl:
    m = re.search(r"^module\s+(\w+)", open(f).read(), re.M)[1]; o = f.split("/")[0] + "/diagram/rtl"
    os.makedirs(o, exist_ok=True); n += 1
    ys += ["design -load semua", f"hierarchy -top {m}", "proc", "opt", f"show -format svg -viewer none -prefix {o}/{m} {m}"]
r = subprocess.run(["yosys", "-q", "-p", "; ".join(ys)], capture_output=True, text=True)
for s in glob.glob("CH0[0-6]/diagram/rtl/*.dot"): os.remove(s)
ada = len(glob.glob("CH0[0-6]/diagram/rtl/*.svg")); print(r.stderr[-800:], f"{len(G)} diagram konsep, {ada}/{n} rangkaian dari RTL")
sys.exit(r.returncode or ada != n)

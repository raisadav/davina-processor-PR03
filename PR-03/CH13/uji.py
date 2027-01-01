E13, J = "evidence/chapter13", "python3 CH13/model/jadwal_mc.py"
CTL, BANK, GATE, CORE = (f"edurv32_{n}.sv" for n in ("mc_controller", "mc_state", "mc_commit_gate", "multicycle_core"))
BEKU = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", *[f"CH06/rtl/edurv32_{n}.sv" for n in ("instruction_fields", "imm_gen", "alu_decode")], *[f"CH07/rtl/edurv32_{n}.sv" for n in ("branch_compare", "control_flow", "pc")],
        *[f"CH08/rtl/edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select")], "CH09/rtl/edurv32_control_unit.sv", *[f"CH10/rtl/edurv32_{n}.sv" for n in ("mem_decode", "load_unit", "store_unit", "mem_path")],
        "CH11/rtl/edurv32_status_compose.sv", "CH11/rtl/edurv32_commit_compose.sv"]
MODEL = ["CH11/tb/edurv32_imem_model.sv", "CH11/tb/edurv32_dmem_model.sv"]


def m(i, nama, file, dari, jadi, harap):
    return dict(id=f"M{i}", nama=nama, file=file, dari=dari, jadi=jadi, harap=harap)


def inti(id, judul, mode, mt, gm, n="", args="", **k):
    p = f"build/{id}.txt"
    return dict(id=id, judul=judul, top=CORE[:-3], rtl=BEKU + [CTL, BANK, GATE, CORE], tb="tb_multicycle_core.sv", tb_tambahan=MODEL, gen=f"{J} program {mode} {p} {n}".strip(), args=f"+id={id} +prog={p} {args}".strip(), mutan=mt,
                gelombang=dict(sinyal=["clk_i", "state_o", "imem_addr_o", "mem_addr_o", "mem_read_o", "mem_write_o", "mem_wstrb_o", "mem_rdata_i", "commit_insn_o", "commit_rd_data_o", "commit_rd_we_o", "retire_o", "commit_valid_o"], lebar=60, mutan=gm), **k)


XTOM = "state_d = is_memory_i ? ST_MEMORY : ST_COMMIT;"
DEF = "default:    begin asing = 1'b1; state_d = ST_COMMIT; end"
KAMPANYE = [
    m(1, "PC diperbarui di FETCH", CORE, ".next_pc_i(pc_we ? next_pc : pc)", ".next_pc_i(pc_we ? next_pc : ir_we ? pc + 32'd4 : pc)", "PC DINI program=A baris=0 .*sesudah FETCH"),
    m(2, "register ditulis di EXECUTE", CORE, ".we_i(rf_we)", ".we_i(rf_we || (exec_we && accept && rf_write))", "REGISTER DINI program=A baris=1 .*sesudah EXECUTE: x2 00000000 menjadi 00000005"),
    m(3, "store menulis di MEMORY", CORE, "assign mem_write_o = mem_write;", "assign mem_write_o = mem_write || (mem_phase && mem_write_raw);", "EFEK DINI program=B baris=3 .*state=MEMORY .*mem_write=1"),
    m(4, "register instruksi selalu menangkap", CORE, ".ir_we_i(ir_we)", ".ir_we_i(1'b1)", "TIDAK DITAHAN program=A baris=0 instr_q .*DECODE"),
    m(5, "operand B tidak ditangkap", BANK, "b_q   <= rs2_value_i;", "b_q   <= b_q;", "REGISTER SEMENTARA program=A baris=2 .*field=b_q expected=00000007 actual=00000000"),
    m(6, "register hasil EXECUTE tidak aktif", CORE, ".exec_we_i(exec_we)", ".exec_we_i(1'b0)", "REGISTER SEMENTARA program=A baris=0 .*state=COMMIT field=exec_q"),
    m(7, "load melewati MEMORY", CORE, ".is_memory_i(mem_supported)", ".is_memory_i(mem_supported && is_store)", "JADWAL program=B baris=4 .*expected=MEMORY actual=COMMIT"),
    m(8, "MDR menangkap setiap siklus", CORE, ".mdr_we_i(mdr_we)", ".mdr_we_i(1'b1)", "TIDAK DITAHAN program=B baris=4 mdr_q .*COMMIT"),
    m(9, "branch membelokkan PC di EXECUTE", CORE, ".next_pc_i(pc_we ? next_pc : pc)", ".next_pc_i(pc_we ? next_pc : exec_we && is_branch && cf_redirect ? cf_next : pc)", "PC DINI program=C baris=2 .*sesudah EXECUTE: 00000008 menjadi 00000004"),
    m(10, "instruksi deferred memajukan PC", GATE, "if (commit_phase_i && final_accept_i) begin", "pc_we_o = commit_phase_i;\n    if (commit_phase_i && final_accept_i) begin", "program=A baris=5 .*insn=00100073 field=next_pc expected=00000014 actual=00000018"),
    m(11, "kontroler mengirim memori langsung ke COMMIT", CTL, XTOM, "state_d = ST_COMMIT;", "JADWAL program=B baris=3 .*expected=MEMORY actual=COMMIT"),
    m(12, "kode state asing kembali ke FETCH diam-diam", CTL, DEF, "default:    state_d = ST_FETCH;", "GANGGUAN kode=5 tidak dilaporkan: state=FETCH"),
    m(13, "default buku: COMMIT tanpa tanda illegal", CTL, DEF, "default:    state_d = ST_COMMIT;", "GANGGUAN kode=5 tidak dilaporkan: state=COMMIT illegal=0"),
]
TESTS = [
    dict(id="RTL13-001", judul="Kontroler fase lima state", top=CTL[:-3], rtl=[CTL], tb="tb_mc_controller.sv", gen=f"{J} fsm build/CH13_fsm.txt", args="+vec=build/CH13_fsm.txt",
         gelombang=dict(sinyal=["clk_i", "is_memory_i", "early_unhandled_i", "mem_complete_i", "state_o", "h_state", "ir_we_o", "operand_we_o", "exec_we_o", "mem_phase_o", "mdr_we_o", "commit_o"], lebar=60, mutan="M1"),
         mutan=[m(1, "LOAD dari EXECUTE ke COMMIT", CTL, XTOM, "state_d = ST_COMMIT;", "dari EXECUTE: memory=1 .*harap=MEMORY dapat=COMMIT"), m(2, "kode asing memulai instruksi baru diam-diam", CTL, DEF, "default:    state_d = ST_FETCH;", "kode ilegal 5"),
                m(3, "instruksi ditolak tetap ke EXECUTE", CTL, "early_unhandled_i ? ST_COMMIT : ST_EXECUTE", "ST_EXECUTE", "dari DECODE: .*ditolak=1 harap=COMMIT dapat=EXECUTE"), m(4, "MEMORY tidak menunggu", CTL, "if (mem_complete_i) state_d = ST_COMMIT;", "state_d = ST_COMMIT;", "dari MEMORY: .*harap=MEMORY dapat=COMMIT")]),
    *[dict(id=i, judul=j, top=BANK[:-3], rtl=[BANK], tb="tb_mc_state.sv", gen=f"{J} bank {b} build/{i}.txt", args=f"+vec=build/{i}.txt +id={i}", gelombang=dict(sinyal=["clk_i", "ir_we_i", "operand_we_i", "exec_we_i", "mdr_we_i", *s], lebar=50, mutan="M1"), mutan=mt) for i, j, b, s, mt in (
        ("RTL13-002", "Penahan instruksi dan operand", "operand", ["instr_i", "instr_q", "pc_i", "instr_pc_q", "rs2_value_i", "b_q"],
         [m(1, "register instruksi selalu aktif", BANK, "if (ir_we_i) begin", "begin", "instr_q enable ir/op/ex/mdr=0"), m(2, "operand B tidak ditangkap", BANK, "b_q   <= rs2_value_i;", "b_q   <= b_q;", "b_q enable .*=01"), m(3, "immediate tertangkap di fase FETCH", BANK, "        imm_q <= imm_i;\n      end", "      end\n      if (ir_we_i) imm_q <= imm_i;", "imm_q")]),
        ("RTL13-003", "Penahan hasil EXECUTE dan data memori", "hasil", ["exec_value_i", "exec_q", "cond_i", "cond_q", "mem_rdata_i", "mdr_q"],
         [m(1, "enable EXECUTE hilang", BANK, "if (exec_we_i) begin", "if (1'b0) begin", "exec_q enable ir/op/ex/mdr=001"), m(2, "MDR menangkap di fase EXECUTE", BANK, "if (mdr_we_i) mdr_q", "if (exec_we_i) mdr_q", "mdr_q enable"), m(3, "syarat cabang tidak disimpan", BANK, "cond_q       <= cond_i;", "", "cond_q enable")]))],
    dict(id="RTL13-004", judul="Gerbang efek samping di COMMIT", top=GATE[:-3], rtl=[GATE], tb="tb_mc_commit_gate.sv", gen=f"{J} gerbang build/CH13_gerbang.txt", args="+vec=build/CH13_gerbang.txt",
         gelombang=dict(sinyal=["commit_phase_i", "final_accept_i", "rf_write_i", "store_i", "rf_we_o", "mem_write_o", "pc_we_o"], lebar=70, mutan="M1"),
         mutan=[m(1, "store menulis sebelum COMMIT", GATE, "mem_write_o = 1'b0;", "mem_write_o = store_i && final_accept_i;", "a_sebelum_commit .*store=1 .*mem_write=1"), m(2, "register ditulis sebelum COMMIT", GATE, "rf_we_o     = 1'b0;", "rf_we_o     = rf_write_i && final_accept_i;", "a_sebelum_commit .*rf_we=1"),
                m(3, "status akhir diabaikan", GATE, "commit_phase_i && final_accept_i", "commit_phase_i", "a_ditolak"), m(4, "PC maju di semua fase", GATE, "pc_we_o     = 1'b0;", "pc_we_o     = final_accept_i;", "a_sebelum_commit .*pc_we=1")]),
    inti("RTL13-005", "Inti multi-cycle terintegrasi, mutan Tabel 13.16", "kampanye", KAMPANYE, "M3", args=f"+gangguan +jejak={E13}/RTL13-005_commit.csv +fase={E13}/RTL13-005_fase.csv", sva=["sva_mc.sv"], sva_mutan="M3"),
    inti("RTL13-RILIS", "Regresi rilis: program Bab 11 di inti multi-cycle", "rilis", [{**KAMPANYE[4], "id": "M1", "harap": "field=b_q"}, {**KAMPANYE[7], "id": "M2", "harap": "mdr_q"}], "M1", n=f"300 {E13}/RTL13-RILIS_coverage.csv"),
]

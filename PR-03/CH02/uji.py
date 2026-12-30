V = "evidence/chapter02/MP02_vektor.txt"
TESTS = [
    dict(id="LIB02", judul="Pustaka: mux 2:1, decoder 2-ke-4, comparator unsigned", top="edurv32_lib2_top", seed=200,
         rtl=["edurv32_mux2_32.sv", "edurv32_decoder.sv", "edurv32_compare_u32.sv", "edurv32_lib2_top.sv"],
         tb="tb_combinational.sv",
         mutan=[dict(id="M1", nama="dua masukan mux tertukar", file="edurv32_mux2_32.sv",
                     dari="sel_i ? d1_i : d0_i", jadi="sel_i ? d0_i : d1_i", harap="mux"),
                dict(id="M2", nama="default dihapus sehingga muncul latch", file="edurv32_decoder.sv",
                     dari="onehot_o = '0;", jadi="", harap="decoder", yosys="[Ll]atch"),
                dict(id="M3", nama="keluaran decoder 1 dan 2 tertukar", file="edurv32_decoder.sv",
                     dari="onehot_o[index_i]", jadi="onehot_o[{index_i[0], index_i[N-1:1]}]", harap="decoder index=1"),
                dict(id="M4", nama="umpan balik kombinasional pada mux", file="edurv32_mux2_32.sv",
                     dari="sel_i ? d1_i : d0_i", jadi="sel_i ? d1_i : y_o", harap="mux", yosys="loop")]),
    dict(id="RTL02-001", judul="Multiplexer berparameter dan kebijakan kode tak terpakai", top="edurv32_mux_n", seed=201,
         rtl=["edurv32_mux_n.sv"], tb="tb_mux_n.sv",
         elab_tolak=[dict(opsi="-DSUMBER=1", top="tb_mux_n_tolak", tb="tb_mux_n_tolak.sv", harap="SOURCES harus"),
                     dict(opsi="-DSUMBER=17", top="tb_mux_n_tolak", tb="tb_mux_n_tolak.sv", harap="SOURCES harus")],
         mutan=[dict(id="M1", nama="kode tak terpakai memilih sumber 0 tanpa error", file="edurv32_mux_n.sv",
                     dari="    y_o     = '0;\n    error_o = 1'b1;", jadi="    y_o     = data_i[0 +: WIDTH];\n    error_o = 1'b0;",
                     harap="tak terpakai"),
                dict(id="M2", nama="selektor menunjuk cabang yang salah", file="edurv32_mux_n.sv",
                     dari="= data_i[k*WIDTH +: WIDTH]", jadi="= data_i[(SOURCES-1-k)*WIDTH +: WIDTH]", harap="SOURCES=2 sel=0")]),
    dict(id="RTL02-002", judul="Decoder pemilih register 5-ke-32", top="edurv32_decoder",
         rtl=["edurv32_decoder.sv"], tb="tb_decoder5.sv",
         mutan=[dict(id="M1", nama="indeks 31 dialiaskan ke 30", file="edurv32_decoder.sv",
                     dari="onehot_o[index_i]", jadi="onehot_o[(index_i == N'(31)) ? N'(30) : index_i]", harap="index=31"),
                dict(id="M2", nama="enable diabaikan", file="edurv32_decoder.sv",
                     dari="if (enable_i)", jadi="", harap="nonaktif")]),
    dict(id="RTL02-003", judul="Priority encoder 8 masukan, 256 pola", top="edurv32_priority_encoder8",
         rtl=["edurv32_priority_encoder8.sv"], tb="tb_priority8.sv",
         mutan=[dict(id="M1", nama="prioritas dibalik (bit rendah menang)", file="edurv32_priority_encoder8.sv",
                     dari="""    if      (request_i[7]) index_o = 3'd7;
    else if (request_i[6]) index_o = 3'd6;
    else if (request_i[5]) index_o = 3'd5;
    else if (request_i[4]) index_o = 3'd4;
    else if (request_i[3]) index_o = 3'd3;
    else if (request_i[2]) index_o = 3'd2;
    else if (request_i[1]) index_o = 3'd1;
    else if (request_i[0]) index_o = 3'd0;""",
                     jadi="""    if      (request_i[0]) index_o = 3'd0;
    else if (request_i[1]) index_o = 3'd1;
    else if (request_i[2]) index_o = 3'd2;
    else if (request_i[3]) index_o = 3'd3;
    else if (request_i[4]) index_o = 3'd4;
    else if (request_i[5]) index_o = 3'd5;
    else if (request_i[6]) index_o = 3'd6;
    else if (request_i[7]) index_o = 3'd7;""", harap="request=00000011")]),
    dict(id="RTL02-004", judul="Comparator signed dan unsigned", top="edurv32_compare32", seed=204,
         rtl=["edurv32_compare32.sv"], tb="tb_compare32.sv",
         mutan=[dict(id="M1", nama="signed less-than memakai perbandingan unsigned", file="edurv32_compare32.sv",
                     dari="($signed(a_i) < $signed(b_i))", jadi="(a_i < b_i)"),
                dict(id="M2", nama="equality mengabaikan bit 31", file="edurv32_compare32.sv",
                     dari="(a_i == b_i)", jadi="(a_i[30:0] == b_i[30:0])")]),
    dict(id="MP02-ROUTER", judul="Mini-project Instruction Field Router", top="edurv32_field_router", seed=2702,
         rtl=["edurv32_decoder.sv", "edurv32_field_router.sv"], tb="tb_field_router.sv", args=f"+vec={V}",
         gen=f"python3 CH02/model/combinational.py {V} 2702",
         gelombang=dict(sinyal=["rs1_i", "rs2_i", "rd_i", "sel_i", "field_o", "illegal_o"], lebar=10),
         mutan=[dict(id="M1", nama="field rs1 dan rs2 tertukar", file="edurv32_field_router.sv",
                     dari="2'b00:   field_o = rs1_i;\n      2'b01:   field_o = rs2_i;",
                     jadi="2'b00:   field_o = rs2_i;\n      2'b01:   field_o = rs1_i;", harap="sel=00"),
                dict(id="M2", nama="alias decoder 31 ke 30", file="edurv32_decoder.sv",
                     dari="onehot_o[index_i]", jadi="onehot_o[(index_i == N'(31)) ? N'(30) : index_i]", harap="harap=31/80000000"),
                dict(id="M3", nama="selektor ilegal lolos tanpa tanda", file="edurv32_field_router.sv",
                     dari="default: illegal_o = 1'b1;", jadi="default: field_o = rs1_i;", harap="sel=11")]),
]

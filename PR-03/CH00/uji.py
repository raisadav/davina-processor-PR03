TESTS = [
    dict(id="CH00-AND", judul="Gerbang AND, bukti PASS-FAIL-PASS pertama", top="and_gate",
         rtl=["and_gate.sv"], tb="and_gate_tb.sv",
         gelombang=dict(sinyal=["a", "b", "y"], lebar=4),
         mutan=[dict(id="M1", nama="AND diganti OR", file="and_gate.sv",
                     dari="a_i & b_i", jadi="a_i | b_i", harap="a=0 b=1 y=1 expected=0")]),
]

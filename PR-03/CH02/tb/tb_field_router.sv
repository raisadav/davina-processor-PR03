// Mini-project Bab 2: RTL dibandingkan dengan vektor model Python.
module tb_field_router;
  `include "uji.svh"
  logic [4:0]  rs1_i, rs2_i, rd_i, field_o, h_field;
  logic [1:0]  sel_i;
  logic [31:0] onehot_o, h_hot;
  logic        illegal_o, h_ill;
  logic [31:0] terlihat = '0;
  int          fd, n_ilegal = 0;
  string       berkas;

  edurv32_field_router dut (.*);

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %h %h %b", rs1_i, rs2_i, rd_i, sel_i, h_field, h_hot, h_ill) == 7) begin
      #1;
      n_cek++;
      terlihat |= onehot_o;
      n_ilegal += int'(illegal_o);
      if ({field_o, onehot_o, illegal_o} !== {h_field, h_hot, h_ill})
        gagal($sformatf("rs1=%0d rs2=%0d rd=%0d sel=%b dapat=%0d/%h/%b harap=%0d/%h/%b", rs1_i, rs2_i, rd_i, sel_i,
                        field_o, onehot_o, illegal_o, h_field, h_hot, h_ill));
    end
    if (terlihat !== 32'hFFFF_FFFF || n_ilegal == 0)
      gagal($sformatf("cakupan kurang: indeks terlihat=%h ilegal=%0d", terlihat, n_ilegal));
    lulus("MP02-ROUTER");
  end
endmodule

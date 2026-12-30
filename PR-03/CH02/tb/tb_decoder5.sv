// RTL02-002: 32 indeks, enable mati/hidup, invariant one-hot. Harapan ditulis per bit.
module tb_decoder5;
  `include "uji.svh"
  logic [4:0]  index_i;
  logic        enable_i;
  logic [31:0] onehot_o;

  edurv32_decoder #(.N(5)) dut (.*);

  initial begin
    mulai();
    for (int i = 0; i < 32; i++) begin
      index_i = i[4:0]; enable_i = 1'b1; #1;
      n_cek++;
      if ($countones(onehot_o) != 1)
        gagal($sformatf("invariant one-hot index=%0d onehot=%h", i, onehot_o));
      for (int b = 0; b < 32; b++) begin
        n_cek++;
        if (onehot_o[b] !== (b == i))
          gagal($sformatf("index=%0d bit=%0d onehot=%h", i, b, onehot_o));
      end
      enable_i = 1'b0; #1;
      n_cek++;
      if (onehot_o !== 32'h0) gagal($sformatf("nonaktif index=%0d onehot=%h", i, onehot_o));
    end
    lulus("RTL02-002");
  end
endmodule

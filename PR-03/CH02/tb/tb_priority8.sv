// RTL02-003: 256 pola. Harapan memakai batas nilai (request >= 2^k), bukan rantai if-else.
module tb_priority8;
  `include "uji.svh"
  logic [7:0] request_i;
  logic [2:0] index_o;
  logic       valid_o;
  int         harap;

  edurv32_priority_encoder8 dut (.*);

  initial begin
    mulai();
    for (int p = 0; p < 256; p++) begin
      request_i = p[7:0];
      harap = 0;
      while (p >= (2 << harap)) harap++;
      #1;
      n_cek++;
      if (valid_o !== (p != 0) || int'(index_o) != harap)
        gagal($sformatf("request=%b dapat=%0d/%b harap=%0d/%b", request_i, index_o, valid_o, harap, p != 0));
    end
    lulus("RTL02-003");
  end
endmodule

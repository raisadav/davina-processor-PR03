// RTL4-005: semua keluaran ALU dibandingkan dengan model Python, plus invariant.
module tb_alu;
  `include "uji.svh"
  logic [31:0] a_i, b_i, result_o, hr;
  logic [3:0]  operation_i;
  logic        zero_o, negative_o, carry_o, overflow_o, illegal_o;
  logic        hz, hn, hc, hv, hi, cek_i = 1'b0;
  int          per_op [0:15];
  int          fd;
  string       berkas;

  edurv32_alu            dut (.*);
  edurv32_alu_invariants inv (.*);

  initial begin
    mulai();
    for (int i = 0; i < 16; i++) per_op[i] = 0;
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %b %b %b %b %b", a_i, b_i, operation_i, hr, hz, hn, hc, hv, hi) == 9) begin
      #1;
      n_cek++;
      per_op[operation_i]++;
      if ({result_o, zero_o, negative_o, carry_o, overflow_o, illegal_o} !== {hr, hz, hn, hc, hv, hi})
        gagal($sformatf("op=%h a=%h b=%h dapat r=%h zncvi=%b%b%b%b%b harap r=%h zncvi=%b%b%b%b%b", operation_i, a_i, b_i,
                        result_o, zero_o, negative_o, carry_o, overflow_o, illegal_o, hr, hz, hn, hc, hv, hi));
      cek_i = 1'b1; #1; cek_i = 1'b0;
    end
    for (int i = 0; i < 16; i++) if (per_op[i] < 81) gagal($sformatf("op=%0h hanya %0d vektor", i, per_op[i]));
    lulus("RTL4-005");
  end
endmodule

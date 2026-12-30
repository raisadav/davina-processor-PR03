// Bab 0: testbench self-checking. Nilai harapan ditulis tangan dari tabel kebenaran.
module and_gate_tb;
  `include "uji.svh"
  logic a, b, y;

  and_gate dut (.a_i(a), .b_i(b), .y_o(y));

  task automatic check(input logic ta, input logic tb, input logic expected);
    a = ta;
    b = tb;
    #1;
    n_cek++;
    if (y !== expected)
      gagal($sformatf("a=%0b b=%0b y=%0b expected=%0b", a, b, y, expected));
  endtask

  initial begin
    mulai();
    check(1'b0, 1'b0, 1'b0);
    check(1'b0, 1'b1, 1'b0);
    check(1'b1, 1'b0, 1'b0);
    check(1'b1, 1'b1, 1'b1);
    lulus("CH00-AND");
  end
endmodule

// RTL01-001: semua 4 kombinasi, 7 keluaran.
// Harapan = tabel kebenaran harfiah yang dibaca dengan indeks {a,b}, bukan ekspresi yang sama dengan RTL.
module tb_logic_unit;
  `include "uji.svh"
  logic a_i, b_i;
  logic and_o, or_o, xor_o, not_a_o, nand_o, nor_o, xnor_o;

  edurv32_logic_unit dut (.*);

  //                          ab: 11 10 01 00
  localparam logic [3:0] T_AND  = 4'b1000;
  localparam logic [3:0] T_OR   = 4'b1110;
  localparam logic [3:0] T_XOR  = 4'b0110;
  localparam logic [3:0] T_NOTA = 4'b0011;
  localparam logic [3:0] T_NAND = 4'b0111;
  localparam logic [3:0] T_NOR  = 4'b0001;
  localparam logic [3:0] T_XNOR = 4'b1001;

  task automatic cek(input string nama, input logic dapat, input logic harap);
    n_cek++;
    if (dapat !== harap)
      gagal($sformatf("%s a=%b b=%b dapat=%b harap=%b", nama, a_i, b_i, dapat, harap));
  endtask

  initial begin
    mulai();
    for (int v = 0; v < 4; v++) begin
      {a_i, b_i} = v[1:0];
      #1;
      cek("AND",   and_o,   T_AND[v]);
      cek("OR",    or_o,    T_OR[v]);
      cek("XOR",   xor_o,   T_XOR[v]);
      cek("NOT_A", not_a_o, T_NOTA[v]);
      cek("NAND",  nand_o,  T_NAND[v]);
      cek("NOR",   nor_o,   T_NOR[v]);
      cek("XNOR",  xnor_o,  T_XNOR[v]);
    end
    lulus("RTL01-001");
  end
endmodule

// RTL13-002 dan RTL13-003: setiap siklus semua sumber diganti nilai acak, jadi register yang tidak boleh berubah langsung ketahuan bila bocor.
module tb_mc_state;
  `include "uji.svh"
  logic clk_i = 1'b0, rst_ni = 1'b0, ir_we_i = 1'b0, operand_we_i = 1'b0, exec_we_i = 1'b0, mdr_we_i = 1'b0, cond_i = 1'b0, target_mis_i = 1'b0, cond_q, target_mis_q;
  logic [31:0] instr_i, pc_i, rs1_value_i, rs2_value_i, imm_i, exec_value_i, mem_rdata_i, instr_q, instr_pc_q, a_q, b_q, imm_q, exec_q, mdr_q;
  logic [31:0] h [0:8], d [0:8];
  string berkas, id, n [0:8];
  int    fd;

  edurv32_mc_state dut (.*);
  always #5 clk_i = ~clk_i;
  always_comb begin
    d[0] = instr_q; d[1] = instr_pc_q; d[2] = a_q; d[3] = b_q; d[4] = imm_q; d[5] = exec_q; d[6] = 32'(cond_q); d[7] = 32'(target_mis_q); d[8] = mdr_q;
  end

  initial begin
    mulai();
    n[0] = "instr_q"; n[1] = "instr_pc_q"; n[2] = "a_q"; n[3] = "b_q"; n[4] = "imm_q"; n[5] = "exec_q"; n[6] = "cond_q"; n[7] = "target_mis_q"; n[8] = "mdr_q";
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec atau id tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(posedge clk_i);
    #1 for (int i = 0; i < 9; i++) if (d[i] !== 32'd0) gagal($sformatf("%s tidak nol sesudah reset: %h", n[i], d[i]));
    rst_ni = 1'b1;
    while ($fscanf(fd, "%1b%1b%1b%1b %h %h %h %h %h %h %h %h %h %h %h %h %h %h %h %h %h %h", ir_we_i, operand_we_i, exec_we_i, mdr_we_i, instr_i, pc_i, rs1_value_i, rs2_value_i, imm_i, exec_value_i, cond_i, target_mis_i, mem_rdata_i,
                   h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7], h[8]) == 22) begin
      @(posedge clk_i);
      #1 n_cek++;
      for (int i = 0; i < 9; i++)
        if (d[i] !== h[i]) gagal($sformatf("%s enable ir/op/ex/mdr=%b%b%b%b harap=%h dapat=%h", n[i], ir_we_i, operand_we_i, exec_we_i, mdr_we_i, h[i], d[i]));
    end
    if (n_cek != 1500) gagal("vektor terpotong");
    lulus(id);
  end
endmodule

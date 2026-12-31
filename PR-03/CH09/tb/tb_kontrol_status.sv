// RTL9-002: menyapu seluruh ruang masukan 2^16; hanya sifat di kontrol_invariants.sv yang menilai.
module tb_kontrol_status;
  `include "uji.svh"
  logic [6:0]  opcode_i = '0;
  logic [2:0]  funct3_i = '0, imm_kind_o;
  logic [3:0]  alu_dec_operation_i = '0, alu_operation_o;
  logic        alu_dec_valid_i = 0, alu_dec_illegal_i = 0, alu_b_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o, cek = 0;
  logic [1:0]  alu_a_sel_o, wb_sel_o;
  int          n_status [3] = '{0, 0, 0};
  edurv32_control_unit dut (.*);
  kontrol_invariants inv (.cek_i(cek), .*);
  initial begin
    mulai();
    for (int i = 0; i < 65536; i++) begin
      {alu_dec_operation_i, alu_dec_valid_i, alu_dec_illegal_i, funct3_i, opcode_i} = i[15:0];
      #1 cek = 1; n_cek++;
      if (supported_o) n_status[0]++; if (deferred_o) n_status[1]++; if (illegal_o) n_status[2]++;
      #1 cek = 0;
    end
    if (n_status[0] == 0 || n_status[1] == 0 || n_status[2] == 0) gagal("ada status yang tidak pernah muncul");
    $display("supported %0d, deferred %0d, illegal %0d dari 65536 kombinasi", n_status[0], n_status[1], n_status[2]);
    lulus("RTL9-002");
  end
endmodule

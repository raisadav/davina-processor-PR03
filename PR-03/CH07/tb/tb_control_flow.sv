// RTL7-003: calon next PC, link, dan status dibandingkan dengan control_flow_model.py.
module tb_control_flow;
  `include "uji.svh"
  logic [31:0] pc_i = '0, rs1_i = '0, rs2_i = '0, imm_i = '0, next_pc_o, link_o, h_next, h_link;
  logic [2:0]  funct3_i = '0;
  logic        is_branch_i = 0, is_jal_i = 0, is_jalr_i = 0, branch_taken_o, redirect_o, target_misaligned_o, illegal_o, cek = 0;
  logic [3:0]  h;
  logic [2:0]  k3;
  string       berkas, csv, nama;
  int          fd, fc = 0;
  edurv32_control_flow dut (.*);
  control_flow_invariants inv (.cek_i(cek), .*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "kasus,pc,rs1,rs2,imm,funct3,br_jal_jalr,harap_next,rtl_next,harap_link,rtl_link,harap_taken_redirect_misaligned_illegal,rtl_status"); end
    while ($fscanf(fd, "%h %h %h %h %h %b %h %h %b %s", pc_i, rs1_i, rs2_i, imm_i, funct3_i, k3, h_next, h_link, h, nama) == 10) begin
      {is_branch_i, is_jal_i, is_jalr_i} = k3;
      #4 n_cek++;
      if (fc != 0 && nama != "acak") $fdisplay(fc, "%s,%h,%h,%h,%h,%0d,%b%b%b,%h,%h,%h,%h,%b,%b", nama, pc_i, rs1_i, rs2_i, imm_i, funct3_i, is_branch_i, is_jal_i, is_jalr_i,
                                               h_next, next_pc_o, h_link, link_o, h, {branch_taken_o, redirect_o, target_misaligned_o, illegal_o});
      if ({next_pc_o, link_o, branch_taken_o, redirect_o, target_misaligned_o, illegal_o} !== {h_next, h_link, h})
        gagal($sformatf("%s pc=%h rs1=%h rs2=%h imm=%h f3=%b kelas=%b%b%b dapat next=%h link=%h status=%b%b%b%b harap next=%h link=%h status=%b", nama, pc_i, rs1_i, rs2_i, imm_i,
                        funct3_i, is_branch_i, is_jal_i, is_jalr_i, next_pc_o, link_o, branch_taken_o, redirect_o, target_misaligned_o, illegal_o, h_next, h_link, h));
      cek = 1; #2 cek = 0; #4;
    end
    if (n_cek < 2000) gagal("vektor terlalu sedikit");
    lulus("RTL7-003");
  end
endmodule

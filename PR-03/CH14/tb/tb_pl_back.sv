// RTL14-003: token yang berbeda-beda masuk berurutan; hasil, rd, niat memori, dan status harus keluar bersama pemiliknya.
module tb_pl_back;
  import edurv32_pipe_pkg::*;
  `include "uji.svh"
  logic clk_i = 1'b0, rst_ni = 1'b0, en_i = 1'b0, ex_valid_i = 1'b0, load_read_o, ex_mem_valid_o, mem_wb_valid_o, h_baca, h_v1, h_v2, h_we, h_rd_mem, h_store, h_nilai, v_we, v_ld, v_st, v_un, v_sup, v_def, v_ill, v_tm;
  logic [1:0]  v_sz;
  logic [31:0] load_addr_o, mem_rdata_i = '0, v_pc, v_insn, v_res, v_wb, v_sd, v_nx, h_addr, h_res1, h_pc, h_insn, h_data, h_nx, h_saddr, h_sdata, d_data;
  logic [4:0]  v_rd, h_rd1, h_rd, h_status, d_rd;
  logic [3:0]  h_strb;
  ex_mem_t ex_mem_i, ex_mem_o;
  mem_wb_t mem_wb_o;
  string berkas;
  int    fd;
  edurv32_pl_back dut (.*);
  always #5 clk_i = ~clk_i;
  assign ex_mem_i = '{pc: v_pc, insn: v_insn, result: v_res, wb_data: v_wb, store_data: v_sd, next_pc: v_nx, rd: v_rd, rf_we: v_we, is_load: v_ld, is_store: v_st, mem_supported: v_ld || v_st, mem_size: v_sz, mem_unsigned: v_un, supported: v_sup, deferred: v_def, illegal: v_ill, target_mis: v_tm};
  assign d_data = mem_wb_o.data; assign d_rd = mem_wb_o.rd;

  task automatic beda(input string n, input logic [31:0] harap, dapat);
    if (dapat !== harap) gagal($sformatf("%s token pc=%h insn=%h harap=%h dapat=%h", n, h_pc, h_insn, harap, dapat));
  endtask

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(posedge clk_i);
    #1 rst_ni = 1'b1;
    while ($fscanf(fd, "%1b%1b %h %h %h %h %h %h %h %1b%1b%1b%2b%1b%1b%1b%1b%1b %h %b %h %b %h %h %b %h %h %h %h %b %h %h %1b%1b %h %h %h %b", en_i, ex_valid_i, v_pc, v_insn, v_res, v_wb, v_sd, v_nx, v_rd, v_we, v_ld, v_st, v_sz, v_un, v_sup, v_def, v_ill, v_tm,
                   mem_rdata_i, h_baca, h_addr, h_v1, h_rd1, h_res1, h_v2, h_pc, h_insn, h_rd, h_data, h_we, h_nx, h_status, h_rd_mem, h_store, h_saddr, h_sdata, h_strb, h_nilai) == 38) begin
      #2;
      if (load_read_o !== h_baca || (h_baca && load_addr_o !== h_addr)) gagal($sformatf("permintaan load harap=%b %h dapat=%b %h", h_baca, h_addr, load_read_o, load_addr_o));
      @(posedge clk_i);
      #1 n_cek++;
      if (ex_mem_valid_o !== h_v1 || mem_wb_valid_o !== h_v2) gagal($sformatf("valid: EX/MEM=%b MEM/WB=%b harap %b %b", ex_mem_valid_o, mem_wb_valid_o, h_v1, h_v2));
      if (h_v1 && (ex_mem_o.rd !== h_rd1 || ex_mem_o.result !== h_res1)) gagal($sformatf("EX/MEM harap rd=%0d hasil=%h dapat rd=%0d hasil=%h", h_rd1, h_res1, ex_mem_o.rd, ex_mem_o.result));
      if (h_v2) begin
        beda("MEM/WB pc", h_pc, mem_wb_o.pc); beda("MEM/WB insn", h_insn, mem_wb_o.insn); beda("MEM/WB rd", 32'(h_rd), 32'(d_rd));
        if (h_nilai) beda("MEM/WB data", h_data, d_data);
        beda("MEM/WB rf_we", 32'(h_we), 32'(mem_wb_o.rf_we)); beda("MEM/WB next_pc", h_nx, mem_wb_o.next_pc); beda("MEM/WB status", 32'(h_status), 32'(mem_wb_o.status)); beda("MEM/WB mem_read", 32'(h_rd_mem), 32'(mem_wb_o.mem_read)); beda("MEM/WB store", 32'(h_store), 32'(mem_wb_o.store));
        if (h_store) begin beda("MEM/WB store_addr", h_saddr, mem_wb_o.store_addr); beda("MEM/WB store_wdata", h_sdata, mem_wb_o.store_wdata); beda("MEM/WB store_wstrb", 32'(h_strb), 32'(mem_wb_o.store_wstrb)); end
      end
    end
    if (n_cek != 1500) gagal($sformatf("vektor terpotong: %0d", n_cek));
    lulus("RTL14-003");
  end
endmodule

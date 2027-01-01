// RTL11-003..005 dan MP11: inti menjalankan program dari memori instruksi; testbench hanya memberi reset, clock, dan memori.
// Setiap siklus satu baris jejak dibandingkan dengan model arsitektur, berhenti pada perbedaan pertama.
`define RF dut.u_regfile.regs_q
module tb_singlecycle_core;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0, mem_read_o, mem_write_o, supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o, commit_valid_o, commit_rd_we_o, ada;
  logic [31:0] imem_addr_o, imem_rdata_i, mem_addr_o, mem_wdata_o, mem_rdata_i, commit_pc_o, commit_insn_o, commit_rd_data_o;
  logic [3:0]  mem_wstrb_o;
  logic [4:0]  commit_rd_addr_o;
  string       id;

  edurv32_singlecycle_core dut (.*);
  edurv32_imem_model u_imem (.addr_i(imem_addr_o), .rdata_o(imem_rdata_i));
  edurv32_dmem_model u_dmem (.clk_i, .addr_i(mem_addr_o), .read_i(mem_read_o), .write_i(mem_write_o), .wdata_i(mem_wdata_o), .wstrb_i(mem_wstrb_o), .rdata_o(mem_rdata_i));
`ifdef VERILATOR
  sva_core a (.*);
`endif
  `include "program.svh"
  always #5 clk_i = ~clk_i;

  task automatic baca_khusus(input string t);
    gagal({"tag tidak dikenal: ", t});
  endtask

  initial begin
    baris_t d;
    mulai();
    if (!$value$plusargs("id=%s", id)) id = "RTL11";
    buka();
    forever begin
      rst_ni = 1'b0;
      muat_program(ada);
      if (!ada) break;
      catat_awal();
      repeat (2) @(posedge clk_i);
      #1 cek_reset();
      if (imem_addr_o !== 32'd0) gagal($sformatf("PC saat reset = %h, harus 0", imem_addr_o));
      #1 rst_ni = 1'b1;
      for (int k = 0; k < n_baris; k++) begin
        @(negedge clk_i);
        #2;
        d = '{pc: commit_pc_o, insn: commit_insn_o, status: {supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o}, next: 32'd0, rd_we: commit_rd_we_o,
              rd: commit_rd_we_o ? commit_rd_addr_o : 5'd0, data: commit_rd_we_o ? commit_rd_data_o : 32'd0, baca: mem_read_o, tulis: mem_write_o,
              addr: (mem_read_o || mem_write_o) ? mem_addr_o : 32'd0, strb: mem_wstrb_o, wdata: mem_wdata_o};
        if (commit_valid_o !== supported_o) gagal($sformatf("commit_valid %b tidak sama dengan supported %b", commit_valid_o, supported_o));
        @(posedge clk_i);
        #1 d.next = imem_addr_o;                                    // PC yang benar-benar dipakai fetch berikutnya
        banding(k, d);
      end
      banding_akhir();
    end
    if (n_program == 0) gagal("tidak ada program");
    $display("%0d program selesai, state akhir register dan memori sama dengan model", n_program);
    lulus(id);
  end
endmodule

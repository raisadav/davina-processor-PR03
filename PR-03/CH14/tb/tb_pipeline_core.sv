// RTL14-005: dua pembanding terpisah, ditambah uji reset di setiap kedalaman isi pipa.
//   1. Jadwal     : tiap siklus, valid dan PC di lima tahap harus sama dengan model jadwal; commit hanya pada siklus yang dijanjikan.
//   2. Arsitektur : setiap commit dibandingkan dengan jejak model sekuensial yang sama dengan Bab 11 dan 13.
`define RF dut.u_regfile.regs_q
module tb_pipeline_core;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0, fetch_valid_i = 1'b0, mem_read_o, mem_write_o, retire_o, commit_rd_we_o, commit_mem_read_o, ada;
  logic [31:0] imem_addr_o, imem_rdata_i, mem_addr_o, mem_wdata_o, mem_rdata_i, commit_pc_o, commit_insn_o, commit_next_pc_o, commit_rd_data_o;
  logic [3:0]  mem_wstrb_o;
  logic [4:0]  occupancy_o, commit_status_o, commit_rd_addr_o;
  string       id, berkas, tahap [0:4];
  logic        j_fetch [0:4095], j_commit [0:4095];
  logic [4:0]  j_valid [0:4095];
  logic [31:0] j_pc [0:4095][0:4], pc0, pc_kini [0:4], bayang [0:31], id_ex_rd, ex_mem_result, mem_wb_data;
  logic [4:0]  mem_wb_rd;
  int          ns, fp = 0, siklus = 0, n_commit = 0, isi [0:5], reset_di [0:5];

  edurv32_pipeline_core dut (.*);
  edurv32_imem_model u_imem (.addr_i(imem_addr_o), .rdata_o(imem_rdata_i));
  edurv32_dmem_model u_dmem (.clk_i, .addr_i(mem_addr_o), .read_i(mem_read_o), .write_i(mem_write_o), .wdata_i(mem_wdata_o), .wstrb_i(mem_wstrb_o), .rdata_o(mem_rdata_i));
`ifdef VERILATOR
  sva_pl a (.load_read(dut.load_read), .if_valid(dut.if_valid), .*);
`endif
  `include "program.svh"
  always #5 clk_i = ~clk_i;
  assign pc_kini[0] = imem_addr_o;
  assign pc_kini[1] = dut.if_id.pc;
  assign pc_kini[2] = dut.id_ex.pc;
  assign pc_kini[3] = dut.ex_mem.pc;
  assign pc_kini[4] = dut.mem_wb.pc;
  assign id_ex_rd = 32'(dut.id_ex.rd); assign ex_mem_result = dut.ex_mem.result; assign mem_wb_rd = dut.mem_wb.rd; assign mem_wb_data = dut.mem_wb.data;   // hanya untuk waveform dan CSV

  task automatic baca_khusus(input string t);
    logic [31:0] p [0:4];
    if (t == "G") void'($fscanf(fd, "%h", pc0));
    else if (t == "S") begin
      void'($fscanf(fd, "%b %b %h %h %h %h %h %b", j_fetch[ns], j_valid[ns], p[0], p[1], p[2], p[3], p[4], j_commit[ns]));
      for (int i = 0; i < 5; i++) j_pc[ns][i] = p[i];
      ns++;
    end else gagal({"tag tidak dikenal: ", t});
  endtask

  // PC reset tetap 0 (blok beku Bab 7). Golden trace buku mulai dari 0x1000, jadi PC awal dipasang testbench saat reset dilepas.
  task automatic mulai_reset();
    rst_ni = 1'b0; fetch_valid_i = 1'b0;
    repeat (2) @(posedge clk_i);
    #2 rst_ni = 1'b1;
    if (pc0 != 32'd0) begin force dut.u_pc.pc_o = pc0; @(posedge clk_i); #1 release dut.u_pc.pc_o; #1; end
    for (int i = 1; i < 32; i++) bayang[i] = `RF[i];
  endtask

  task automatic satu_siklus(input int c, inout int k);
    baris_t d;
    fetch_valid_i = j_fetch[c];
    @(negedge clk_i);
    #2 siklus++;
    isi[$countones(occupancy_o)]++;
    if (fp != 0) $fdisplay(fp, "%s,%0d,%b,%s,%s,%s,%s,%s,%b,%h,%h,%b,%0d,%h,%b", nama, c + 1, occupancy_o, sel(0), sel(1), sel(2), sel(3), sel(4), retire_o, retire_o ? commit_pc_o : 32'd0, retire_o ? commit_insn_o : 32'd0, commit_rd_we_o, commit_rd_we_o ? commit_rd_addr_o : 5'd0, commit_rd_we_o ? commit_rd_data_o : 32'd0, mem_write_o);
    if (occupancy_o !== j_valid[c]) gagal($sformatf("JADWAL program=%s siklus=%0d valid IF/ID/EX/MEM/WB expected=%b actual=%b", nama, c + 1, j_valid[c], occupancy_o));
    for (int t = 0; t < 5; t++)
      if (j_valid[c][4 - t] && pc_kini[t] !== j_pc[c][t]) gagal($sformatf("TOKEN program=%s siklus=%0d tahap=%s expected_pc=%h actual_pc=%h", nama, c + 1, tahap[t], j_pc[c][t], pc_kini[t]));
    if (retire_o !== j_commit[c]) gagal($sformatf("WAKTU COMMIT program=%s siklus=%0d expected=%b actual=%b status=%b", nama, c + 1, j_commit[c], retire_o, commit_status_o));
    if (!j_commit[c] && (commit_rd_we_o || mem_write_o)) gagal($sformatf("EFEK TANPA COMMIT program=%s siklus=%0d occupancy=%b rf_we=%b rd=x%0d mem_write=%b", nama, c + 1, occupancy_o, commit_rd_we_o, commit_rd_addr_o, mem_write_o));
    if (retire_o) begin
      n_commit++;
      d = '{pc: commit_pc_o, insn: commit_insn_o, status: commit_status_o, next: commit_next_pc_o, rd_we: commit_rd_we_o, rd: commit_rd_we_o ? commit_rd_addr_o : 5'd0, data: commit_rd_we_o ? commit_rd_data_o : 32'd0,
            baca: commit_mem_read_o, tulis: mem_write_o, addr: mem_write_o ? mem_addr_o : commit_mem_read_o ? dut.mem_wb.store_addr : 32'd0, strb: mem_wstrb_o, wdata: mem_wdata_o};
      banding(k, d);
      if (acuan[k].rd_we) bayang[acuan[k].rd] = acuan[k].data;
      k++;
    end
    @(posedge clk_i);
    #1 for (int i = 1; i < 32; i++) if (`RF[i] !== bayang[i]) gagal($sformatf("REGISTER program=%s sesudah siklus %0d: x%0d expected=%h actual=%h", nama, c + 1, i, bayang[i], `RF[i]));
  endtask

  function automatic string sel(input int t);
    return occupancy_o[4 - t] ? $sformatf("%h", pc_kini[t]) : "-";
  endfunction

  initial begin
    int k;
    logic [31:0] awal_r [0:31], awal_m [0:4095];
    mulai();
    tahap[0] = "IF"; tahap[1] = "ID"; tahap[2] = "EX"; tahap[3] = "MEM"; tahap[4] = "WB";
    for (int i = 0; i < 6; i++) begin isi[i] = 0; reset_di[i] = 0; end
    if (!$value$plusargs("id=%s", id)) id = "RTL14-005";
    buka();
    if ($value$plusargs("pipa=%s", berkas)) begin
      fp = $fopen(berkas, "w");
      $fdisplay(fp, "program,siklus,valid_IF_ID_EX_MEM_WB,IF,ID,EX,MEM,WB,commit,commit_pc,commit_insn,rf_we,rd,rd_data,mem_write");
    end
    forever begin
      rst_ni = 1'b0; ns = 0; pc0 = 32'd0;
      muat_program(ada);
      if (!ada) break;
      catat_awal();
      mulai_reset();
      cek_reset();
      if ($test$plusargs("reset_dalam") && n_baris >= 5 && ns >= 6) begin   // reset mendadak saat pipa berisi 1, 2, 3, 4, lalu 5 token, dan saat mengosong
        for (int dalam = 1; dalam <= ns && dalam <= 8; dalam++) begin
          for (int i = 1; i < 32; i++) begin awal_r[i] = reg_awal[i]; `RF[i] = reg_awal[i]; bayang[i] = reg_awal[i]; end
          for (int i = 0; i < 4096; i++) u_dmem.words[i] = mem_awal[i];
          k = 0;
          for (int c = 0; c < dalam; c++) satu_siklus(c, k);
          fetch_valid_i = dalam < ns ? j_fetch[dalam] : 1'b0;              // token yang sedang di-fetch ikut dihitung
          #1 reset_di[$countones(occupancy_o)]++;
          for (int i = 0; i < 4096; i++) awal_m[i] = u_dmem.words[i];
          #1 rst_ni = 1'b0; fetch_valid_i = 1'b0;
          #1 n_cek++;
          if (occupancy_o !== 5'b0 || retire_o || commit_rd_we_o || mem_write_o) gagal($sformatf("RESET DALAM program=%s sesudah %0d siklus: occupancy=%b retire=%b rf_we=%b mem_write=%b, semua harus 0", nama, dalam, occupancy_o, retire_o, commit_rd_we_o, mem_write_o));
          #1 rst_ni = 1'b1;
          repeat (6) begin
            @(posedge clk_i);
            #1 if (occupancy_o !== 5'b0 || retire_o) gagal($sformatf("TOKEN BASI program=%s muncul sesudah reset di siklus %0d: occupancy=%b", nama, dalam, occupancy_o));
          end
          for (int i = 1; i < 32; i++) if (`RF[i] !== bayang[i]) gagal($sformatf("RESET DALAM mengubah x%0d", i));
          for (int i = 0; i < 4096; i++) if (u_dmem.words[i] !== awal_m[i]) gagal($sformatf("RESET DALAM mengubah mem[%h]", i * 4));
          mulai_reset();
        end
        for (int i = 1; i < 32; i++) begin `RF[i] = reg_awal[i]; bayang[i] = reg_awal[i]; end
        for (int i = 0; i < 4096; i++) u_dmem.words[i] = mem_awal[i];
      end
      k = 0;
      for (int c = 0; c < ns; c++) satu_siklus(c, k);
      fetch_valid_i = 1'b0;
      if (k != n_baris) gagal($sformatf("JUMLAH COMMIT program=%s expected=%0d actual=%0d", nama, n_baris, k));
      repeat (2) begin @(negedge clk_i); #1 if (occupancy_o !== 5'b0 || retire_o) gagal($sformatf("program=%s pipa tidak kosong di akhir: %b", nama, occupancy_o)); end
      banding_akhir();
    end
    if (n_program == 0) gagal("tidak ada program");
    $display("%0d program, %0d commit, %0d siklus", n_program, n_commit, siklus);
    $display("siklus dengan isi pipa 0..5: %0d %0d %0d %0d %0d %0d | reset saat isi pipa 0..5: %0d %0d %0d %0d %0d %0d", isi[0], isi[1], isi[2], isi[3], isi[4], isi[5], reset_di[0], reset_di[1], reset_di[2], reset_di[3], reset_di[4], reset_di[5]);
    if ($test$plusargs("reset_dalam") && (reset_di[1] == 0 || reset_di[2] == 0 || reset_di[3] == 0 || reset_di[4] == 0 || reset_di[5] == 0)) gagal("kedalaman reset belum lengkap");
    lulus(id);
  end
endmodule

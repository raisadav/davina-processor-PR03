// RTL13-005: dua pembanding yang terpisah.
//   1. Jadwal  : tiap siklus, state harus sama dengan model jadwal; register sementara harus berisi nilai yang benar dan diam di luar fasenya;
//                register, memori, dan PC tidak boleh berubah sebelum COMMIT.
//   2. Arsitektur: di COMMIT, satu baris jejak dibandingkan dengan model arsitektur, sama persis dengan yang dipakai Bab 11.
// Memori instruksi sengaja memberi kata acak di luar FETCH: inti harus memakai instruksi yang sudah ditangkapnya.
`define RF dut.u_regfile.regs_q
module tb_multicycle_core;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0, mem_read_o, mem_write_o, supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o, commit_valid_o, commit_rd_we_o, retire_o, ada;
  logic [31:0] imem_addr_o, imem_rdata_i, imem_kata, mem_addr_o, mem_wdata_o, mem_rdata_i, commit_pc_o, commit_insn_o, commit_rd_data_o;
  logic [3:0]  mem_wstrb_o;
  logic [4:0]  commit_rd_addr_o;
  logic [2:0]  state_o;
  string       id, fase [0:2047], berkas, urutan;
  logic [31:0] h_a [0:2047], h_b [0:2047], h_imm [0:2047], h_exec [0:2047], h_mdr [0:2047];
  logic [4:0]  h_nilai [0:2047];                                        // a, b, imm, exec, mdr: 1 = dinilai
  logic [31:0] bayang [0:31];
  int          kc, ff = 0, siklus = 0, n_instr = 0;
  logic [2:0]  kode_asing = 3'd5;

  edurv32_multicycle_core dut (.*);
  edurv32_imem_model u_imem (.addr_i(imem_addr_o), .rdata_o(imem_kata));
  edurv32_dmem_model u_dmem (.clk_i, .addr_i(mem_addr_o), .read_i(mem_read_o), .write_i(mem_write_o), .wdata_i(mem_wdata_o), .wstrb_i(mem_wstrb_o), .rdata_o(mem_rdata_i));
  assign imem_rdata_i = (state_o == 3'd0) ? imem_kata : ~imem_kata;
`ifdef VERILATOR
  sva_mc a (.instr_q(dut.instr_q), .is_memory_i(dut.mem_supported), .rf_we(dut.rf_we), .pc_we(dut.pc_we), .*);
`endif
  `include "program.svh"
  always #5 clk_i = ~clk_i;

  task automatic baca_khusus(input string t);
    if (t != "C") gagal({"tag tidak dikenal: ", t});
    void'($fscanf(fd, "%s %b %h %h %h %h %h", urutan, h_nilai[kc], h_a[kc], h_b[kc], h_imm[kc], h_exec[kc], h_mdr[kc]));
    fase[kc] = urutan;
    kc++;
  endtask

  function automatic logic [2:0] kode(input byte c);
    case (c) "F": return 3'd0; "D": return 3'd1; "X": return 3'd2; "M": return 3'd3; default: return 3'd4; endcase
  endfunction
  function automatic string huruf(input logic [2:0] s);
    case (s) 3'd0: return "FETCH"; 3'd1: return "DECODE"; 3'd2: return "EXECUTE"; 3'd3: return "MEMORY"; 3'd4: return "COMMIT"; default: return $sformatf("KODE_%0d", s); endcase
  endfunction

  task automatic sementara(input int k, input string n, input logic nilai, input logic [31:0] harap, dapat);
    if (nilai && dapat !== harap) gagal($sformatf("REGISTER SEMENTARA program=%s baris=%0d pc=%h insn=%h state=%s field=%s expected=%h actual=%h", nama, k, acuan[k].pc, acuan[k].insn, huruf(state_o), n, harap, dapat));
  endtask

  initial begin
    baris_t d;
    logic [31:0] q_instr, q_a, q_exec, q_mdr;
    logic [2:0]  s;
    mulai();
    if (!$value$plusargs("id=%s", id)) id = "RTL13-005";
    buka();
    if ($value$plusargs("fase=%s", berkas)) begin
      ff = $fopen(berkas, "w");
      $fdisplay(ff, "program,siklus,instruksi_ke,state,pc_arsitektur,instr_q,instr_pc_q,a_q,b_q,imm_q,exec_q,mdr_q,mem_read,mem_write,rf_we,pc_we");
    end
    forever begin
      rst_ni = 1'b0; kc = 0;
      muat_program(ada);
      if (!ada) break;
      if (kc != n_baris) gagal("jadwal fase tidak lengkap");
      catat_awal();
      repeat (2) @(posedge clk_i);
      #1 cek_reset();
      if (state_o !== 3'd0 || imem_addr_o !== 32'd0) gagal($sformatf("reset: state=%s pc=%h", huruf(state_o), imem_addr_o));
      #1 rst_ni = 1'b1;
      for (int i = 1; i < 32; i++) bayang[i] = `RF[i];
      for (int k = 0; k < n_baris; k++) begin
        d = '0;
        urutan = fase[k];
        for (int f = 0; f < urutan.len(); f++) begin
          @(negedge clk_i);
          #2 siklus++;
          s = kode(urutan[f]);
          if (ff != 0) $fdisplay(ff, "%s,%0d,%0d,%s,%h,%h,%h,%h,%h,%h,%h,%h,%b,%b,%b,%b", nama, siklus, k, huruf(state_o), imem_addr_o, dut.instr_q, dut.instr_pc_q, dut.a_q, dut.b_q, dut.imm_q, dut.exec_q, dut.mdr_q, mem_read_o, mem_write_o, dut.rf_we, dut.pc_we);
          if (state_o !== s) gagal($sformatf("JADWAL program=%s baris=%0d siklus_ke=%0d pc=%h insn=%h expected=%s actual=%s", nama, k, f + 1, acuan[k].pc, acuan[k].insn, huruf(s), huruf(state_o)));
          if (s != 3'd4 && (dut.rf_we || mem_write_o || dut.pc_we)) gagal($sformatf("EFEK DINI program=%s baris=%0d insn=%h state=%s rf_we=%b mem_write=%b pc_we=%b", nama, k, acuan[k].insn, huruf(state_o), dut.rf_we, mem_write_o, dut.pc_we));
          if (s != 3'd3 && mem_read_o) gagal($sformatf("BACA DI LUAR MEMORY program=%s baris=%0d state=%s", nama, k, huruf(state_o)));
          if (s != 3'd0) begin sementara(k, "instr_q", 1'b1, acuan[k].insn, dut.instr_q); sementara(k, "instr_pc_q", 1'b1, acuan[k].pc, dut.instr_pc_q); end
          if (f >= 2) begin sementara(k, "a_q", h_nilai[k][4], h_a[k], dut.a_q); sementara(k, "b_q", h_nilai[k][3], h_b[k], dut.b_q); sementara(k, "imm_q", h_nilai[k][2], h_imm[k], dut.imm_q); end
          if (f >= 3) sementara(k, "exec_q", h_nilai[k][1], h_exec[k], dut.exec_q);
          if (f >= 4) sementara(k, "mdr_q", h_nilai[k][0], h_mdr[k], dut.mdr_q);
          if (mem_read_o) begin d.baca = 1'b1; d.addr = mem_addr_o; end
          if (s == 3'd4) begin
            if (retire_o !== 1'b1) gagal("retire_o mati di COMMIT");
            d.pc = commit_pc_o; d.insn = commit_insn_o; d.status = {supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o};
            d.rd_we = commit_rd_we_o; d.rd = commit_rd_we_o ? commit_rd_addr_o : 5'd0; d.data = commit_rd_we_o ? commit_rd_data_o : 32'd0;
            d.tulis = mem_write_o; d.strb = mem_wstrb_o; d.wdata = mem_wdata_o;
            if (mem_write_o) d.addr = mem_addr_o;
          end
          q_instr = dut.instr_q; q_a = dut.a_q; q_exec = dut.exec_q; q_mdr = dut.mdr_q;
          @(posedge clk_i);
          #1;
          if (s != 3'd0 && dut.instr_q !== q_instr) gagal($sformatf("TIDAK DITAHAN program=%s baris=%0d instr_q berubah sesudah %s: %h menjadi %h", nama, k, huruf(s), q_instr, dut.instr_q));
          if (s != 3'd1 && dut.a_q !== q_a)         gagal($sformatf("TIDAK DITAHAN program=%s baris=%0d a_q berubah sesudah %s", nama, k, huruf(s)));
          if (s != 3'd2 && dut.exec_q !== q_exec)   gagal($sformatf("TIDAK DITAHAN program=%s baris=%0d exec_q berubah sesudah %s", nama, k, huruf(s)));
          if (s != 3'd3 && dut.mdr_q !== q_mdr)     gagal($sformatf("TIDAK DITAHAN program=%s baris=%0d mdr_q berubah sesudah %s: %h menjadi %h", nama, k, huruf(s), q_mdr, dut.mdr_q));
          if (s != 3'd4) begin
            if (imem_addr_o !== acuan[k].pc) gagal($sformatf("PC DINI program=%s baris=%0d insn=%h sesudah %s: %h menjadi %h", nama, k, acuan[k].insn, huruf(s), acuan[k].pc, imem_addr_o));
            for (int i = 1; i < 32; i++) if (`RF[i] !== bayang[i]) gagal($sformatf("REGISTER DINI program=%s baris=%0d insn=%h sesudah %s: x%0d %h menjadi %h", nama, k, acuan[k].insn, huruf(s), i, bayang[i], `RF[i]));
          end
        end
        d.next = imem_addr_o;
        banding(k, d);
        if (acuan[k].rd_we) bayang[acuan[k].rd] = acuan[k].data;
        n_instr++;
      end
      banding_akhir();
      if ($test$plusargs("gangguan")) gangguan();
    end
    if (n_program == 0) gagal("tidak ada program");
    $display("%0d program, %0d instruksi, %0d siklus, CPI terukur %0.3f", n_program, n_instr, siklus, real'(siklus) / real'(n_instr));
    lulus(id);
  end

  // Kode state asing di tengah instruksi (HDS-MC-045): harus dilaporkan illegal di COMMIT, tanpa efek, lalu instruksi yang sama diambil lagi.
  task automatic gangguan();
    logic [31:0] pc0;
    for (int k = 5; k < 8; k++) begin
      while (state_o !== 3'd1) begin @(posedge clk_i); #1; end
      pc0 = imem_addr_o;
      kode_asing = k[2:0];
      force dut.u_ctl.state_q = kode_asing;
      @(posedge clk_i);
      #1 release dut.u_ctl.state_q;
      #1 n_cek++;
      if (dut.rf_we || mem_write_o || dut.pc_we) gagal($sformatf("GANGGUAN kode=%0d ada efek samping", k));
      @(posedge clk_i);
      #1;
      if (state_o !== 3'd4 || !illegal_o || !retire_o || supported_o) gagal($sformatf("GANGGUAN kode=%0d tidak dilaporkan: state=%s illegal=%b retire=%b supported=%b", k, huruf(state_o), illegal_o, retire_o, supported_o));
      @(posedge clk_i);
      #1;
      if (state_o !== 3'd0 || imem_addr_o !== pc0) gagal($sformatf("GANGGUAN kode=%0d: state=%s pc=%h, harus FETCH di %h", k, huruf(state_o), imem_addr_o, pc0));
      for (int i = 1; i < 32; i++) if (`RF[i] !== bayang[i]) gagal($sformatf("GANGGUAN kode=%0d mengubah x%0d", k, i));
    end
  endtask
endmodule

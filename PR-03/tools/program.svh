// Pemuat program dan pembanding jejak untuk inti utuh (Bab 11, 13, 14). Di-include di dalam testbench setelah uji.svh.
// Berkas program dibuat CH11/model/arsitektur.py. Testbench menyediakan: u_imem, u_dmem, dan `RF (jalur ke regs_q).
typedef struct packed {
  logic [31:0] pc, insn;
  logic [4:0]  status;                 // supported, deferred, illegal, access-misaligned, target-misaligned
  logic [31:0] next;
  logic        rd_we;
  logic [4:0]  rd;
  logic [31:0] data;
  logic        baca, tulis;
  logic [31:0] addr;
  logic [3:0]  strb;
  logic [31:0] wdata;
} baris_t;

baris_t      acuan [0:2047];
logic [31:0] reg_akhir [0:31], mem_akhir [0:4095];
string       nama = "-", tag;
int          fd, fj = 0, n_baris, n_program = 0, n_mem;
int          idx_mem [0:4095];

task automatic buka();
  string berkas;
  if (!$value$plusargs("prog=%s", berkas)) gagal("plusarg prog tidak ada");
  fd = $fopen(berkas, "r");
  if (fd == 0) gagal("berkas program tidak terbuka");
  if ($value$plusargs("jejak=%s", berkas)) begin
    fj = $fopen(berkas, "w");
    $fdisplay(fj, "program,cycle,pc,instruction,status,next_pc,rd_we,rd,rd_data,mem_read,mem_write,mem_addr,mem_wstrb,mem_wdata");
  end
endtask

// Tag yang bukan milik berkas ini diserahkan ke baca_khusus() milik testbench.
task automatic muat_program(output logic ada);
  logic [31:0] a, b;
  baris_t      t;
  int          k;
  ada = 1'b0;
  k = $fscanf(fd, "%s %s %d", tag, nama, n_baris);
  if (k == 3) begin
    ada = 1'b1; n_program++; k = 0; n_mem = 0;
    for (int i = 0; i < 256; i++) u_imem.words[i] = 32'h0010_0073;              // EBREAK di luar program
    for (int i = 0; i < 4096; i++) begin u_dmem.words[i] = 32'd0; mem_akhir[i] = 32'd0; end
    while ($fscanf(fd, "%s", tag) == 1 && tag != "E") begin
      if (tag == "T") begin
        void'($fscanf(fd, "%h %h %h %h %h %h %h %h %h %h %h %h", t.pc, t.insn, t.status, t.next, t.rd_we, t.rd, t.data, t.baca, t.tulis, t.addr, t.strb, t.wdata));
        acuan[k] = t; k++;
      end else if (tag == "I" || tag == "R" || tag == "D" || tag == "X" || tag == "M") begin
        void'($fscanf(fd, "%h %h", a, b));
        if (tag == "I") u_imem.words[a[7:0]] = b;
        if (tag == "R") `RF[a[4:0]] = b;
        if (tag == "D") u_dmem.words[a[11:0]] = b;
        if (tag == "X") reg_akhir[a[4:0]] = b;
        if (tag == "M") mem_akhir[a[11:0]] = b;
      end else baca_khusus(tag);
    end
    void'($fscanf(fd, "%d %d", a, b));
    if (k != n_baris) gagal($sformatf("%s: jejak acuan terpotong", nama));
  end
endtask

function automatic string nama_status(input logic [4:0] s);
  case (s)
    5'b10000: return "SUPPORTED";
    5'b01000: return "DEFERRED";
    5'b00100: return "ILLEGAL";
    5'b00010: return "ACCESS_MISALIGNED";
    5'b00001: return "TARGET_MISALIGNED";
    default:  return $sformatf("STATUS_%b", s);
  endcase
endfunction

task automatic selisih(input int k, input string kolom, input logic [31:0] harap, dapat);
  gagal($sformatf("FIRST DIVERGENCE program=%s baris=%0d pc=%h insn=%h field=%s expected=%h actual=%h", nama, k, acuan[k].pc, acuan[k].insn, kolom, harap, dapat));
endtask

// Bandingkan baris ke-k kolom demi kolom; kolom pertama yang berbeda yang dilaporkan.
task automatic banding(input int k, input baris_t d);
  baris_t h = acuan[k];
  n_cek++;
  if (fj != 0) $fdisplay(fj, "%s,%0d,%h,%h,%s,%h,%0d,%0d,%h,%0d,%0d,%h,%b,%h", nama, k, d.pc, d.insn, nama_status(d.status), d.next, d.rd_we, d.rd, d.data, d.baca, d.tulis, d.addr, d.strb, d.wdata);
  if (d.pc     !== h.pc)     selisih(k, "pc", h.pc, d.pc);
  if (d.insn   !== h.insn)   selisih(k, "instruction", h.insn, d.insn);
  if (d.status !== h.status) begin
    $display("status: expected=%s actual=%s", nama_status(h.status), nama_status(d.status));
    selisih(k, "status", 32'(h.status), 32'(d.status));
  end
  if (d.rd_we  !== h.rd_we)  selisih(k, "rd_we", 32'(h.rd_we), 32'(d.rd_we));
  if (d.rd     !== h.rd)     selisih(k, "rd", 32'(h.rd), 32'(d.rd));
  if (d.data   !== h.data)   selisih(k, "rd_data", h.data, d.data);
  if (d.baca   !== h.baca)   selisih(k, "mem_read", 32'(h.baca), 32'(d.baca));
  if (d.tulis  !== h.tulis)  selisih(k, "mem_write", 32'(h.tulis), 32'(d.tulis));
  if (d.addr   !== h.addr)   selisih(k, "mem_addr", h.addr, d.addr);
  if (d.strb   !== h.strb)   selisih(k, "mem_wstrb", 32'(h.strb), 32'(d.strb));
  if (d.wdata  !== h.wdata)  selisih(k, "mem_wdata", h.wdata, d.wdata);
  if (d.next   !== h.next)   selisih(k, "next_pc", h.next, d.next);
endtask

// Isi state sesudah program: semua register dan seluruh memori data, bukan hanya yang disebut jejak.
task automatic banding_akhir();
  for (int i = 1; i < 32; i++) if (`RF[i] !== reg_akhir[i]) gagal($sformatf("STATE AKHIR program=%s x%0d expected=%h actual=%h", nama, i, reg_akhir[i], `RF[i]));
  for (int i = 0; i < 4096; i++) if (u_dmem.words[i] !== mem_akhir[i]) gagal($sformatf("STATE AKHIR program=%s mem[%h] expected=%h actual=%h", nama, i * 4, mem_akhir[i], u_dmem.words[i]));
endtask

// Selama reset ditahan, register dan memori harus tetap sama dengan isi awal (ADR-CORE-001).
logic [31:0] reg_awal [0:31], mem_awal [0:4095];
task automatic catat_awal();
  for (int i = 1; i < 32; i++) reg_awal[i] = `RF[i];
  for (int i = 0; i < 4096; i++) mem_awal[i] = u_dmem.words[i];
endtask
task automatic cek_reset();
  for (int i = 1; i < 32; i++) if (`RF[i] !== reg_awal[i]) gagal($sformatf("RESET program=%s x%0d berubah selama reset: semula=%h sekarang=%h", nama, i, reg_awal[i], `RF[i]));
  for (int i = 0; i < 4096; i++) if (u_dmem.words[i] !== mem_awal[i]) gagal($sformatf("RESET program=%s mem[%h] berubah selama reset: semula=%h sekarang=%h", nama, i * 4, mem_awal[i], u_dmem.words[i]));
endtask

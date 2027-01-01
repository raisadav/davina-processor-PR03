// Isi setiap batas tahap (HDS-PL-011..015, 020). Semua field milik SATU instruksi; pemakainya ada di CH14/JAWABAN.md.
// Bit valid sengaja tidak masuk struct: ia disimpan edurv32_pipe_reg di sebelah payload.
package edurv32_pipe_pkg;
  typedef struct packed {
    logic [31:0] pc;
    logic [31:0] insn;
  } if_id_t;

  typedef struct packed {
    logic [31:0] pc;
    logic [31:0] insn;
    logic [31:0] rs1_data;
    logic [31:0] rs2_data;
    logic [31:0] imm;
    logic [4:0]  rd;
    logic [2:0]  funct3;
    logic [3:0]  alu_op;
    logic [1:0]  a_sel;
    logic        b_sel;
    logic [1:0]  wb_sel;
    logic        rf_we;              // niat menulis rd, belum izin
    logic        is_branch;
    logic        is_jal;
    logic        is_jalr;
    logic        is_load;
    logic        is_store;
    logic        mem_supported;
    logic [1:0]  mem_size;
    logic        mem_unsigned;
    logic        supported;          // status Bab 9 dan Bab 10 apa adanya
    logic        deferred;
    logic        illegal;
  } id_ex_t;

  typedef struct packed {
    logic [31:0] pc;
    logic [31:0] insn;
    logic [31:0] result;             // hasil ALU atau alamat efektif
    logic [31:0] wb_data;            // calon writeback non-load
    logic [31:0] store_data;
    logic [31:0] next_pc;
    logic [4:0]  rd;
    logic        rf_we;
    logic        is_load;
    logic        is_store;
    logic        mem_supported;
    logic [1:0]  mem_size;
    logic        mem_unsigned;
    logic        supported;
    logic        deferred;
    logic        illegal;
    logic        target_mis;
  } ex_mem_t;

  typedef struct packed {
    logic [31:0] pc;
    logic [31:0] insn;
    logic [4:0]  rd;
    logic [31:0] data;
    logic        rf_we;
    logic [31:0] next_pc;
    logic [4:0]  status;             // supported, deferred, illegal, access-misaligned, target-misaligned
    logic        mem_read;           // bukti bahwa load membaca memori di tahap MEM
    logic        store;
    logic [31:0] store_addr;
    logic [31:0] store_wdata;
    logic [3:0]  store_wstrb;
  } mem_wb_t;
endpackage

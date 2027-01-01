// RTL14-003: batas EX/MEM, pekerjaan tahap MEM, batas MEM/WB (HDS-PL-013..015, 024, 026, 027, 034).
// Load membaca memori di MEM. Store hanya DISIAPKAN di sini; tulisannya dilepas di WB.
module edurv32_pl_back
  import edurv32_pipe_pkg::*;
(
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,
  input  logic        ex_valid_i,
  input  ex_mem_t     ex_mem_i,
  output logic [31:0] load_addr_o,
  output logic        load_read_o,
  input  logic [31:0] mem_rdata_i,
  output logic        ex_mem_valid_o,
  output ex_mem_t     ex_mem_o,
  output logic        mem_wb_valid_o,
  output mem_wb_t     mem_wb_o
);
  mem_wb_t     mem_wb_d;
  logic [31:0] addr, load_data, wdata;
  logic [3:0]  wstrb;
  logic        read_raw, write_raw, access_raw, sup, def, ill, mis_akses, mis_target;

  edurv32_pipe_reg #(.W($bits(ex_mem_t))) u_ex_mem (.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(ex_valid_i), .payload_i(ex_mem_i), .valid_o(ex_mem_valid_o), .payload_o(ex_mem_o));

  // ---- MEM: blok beku Bab 10 dan penyusun status Bab 11 ----
  edurv32_mem_path   u_mem_path (.is_load_i(ex_mem_o.is_load), .is_store_i(ex_mem_o.is_store), .supported_i(ex_mem_o.mem_supported), .size_i(ex_mem_o.mem_size), .effective_addr_i(ex_mem_o.result), .mem_addr_o(addr), .mem_read_o(read_raw), .mem_write_o(write_raw), .access_misaligned_o(access_raw));
  edurv32_load_unit  u_load     (.mem_rdata_i, .byte_offset_i(ex_mem_o.result[1:0]), .size_i(ex_mem_o.mem_size), .unsigned_i(ex_mem_o.mem_unsigned), .load_data_o(load_data));
  edurv32_store_unit u_store    (.rs2_data_i(ex_mem_o.store_data), .byte_offset_i(ex_mem_o.result[1:0]), .size_i(ex_mem_o.mem_size), .mem_wdata_o(wdata), .mem_wstrb_o(wstrb));
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_status_compose u_status (
    .aktif_i(1'b1), .ch9_supported_i(ex_mem_o.supported), .ch9_deferred_i(ex_mem_o.deferred), .ch9_illegal_i(ex_mem_o.illegal), .is_load_i(ex_mem_o.is_load), .is_store_i(ex_mem_o.is_store),
    .mem_supported_i(ex_mem_o.mem_supported), .mem_illegal_i(1'b0), .internal_illegal_i(1'b0), .access_misaligned_i(access_raw), .target_misaligned_i(ex_mem_o.target_mis),
    .raw_supported_o(), .supported_o(sup), .deferred_o(def), .illegal_o(ill), .access_misaligned_o(mis_akses), .target_misaligned_o(mis_target)
  );
  /* verilator lint_on PINCONNECTEMPTY */
  assign load_addr_o = addr;
  assign load_read_o = ex_mem_valid_o && read_raw;

  // ---- MEM/WB ----
  always_comb begin
    mem_wb_d.pc          = ex_mem_o.pc;
    mem_wb_d.insn        = ex_mem_o.insn;
    mem_wb_d.rd          = ex_mem_o.rd;
    mem_wb_d.data        = ex_mem_o.is_load ? load_data : ex_mem_o.wb_data;
    mem_wb_d.rf_we       = ex_mem_o.rf_we;
    mem_wb_d.next_pc     = ex_mem_o.next_pc;
    mem_wb_d.status      = {sup, def, ill, mis_akses, mis_target};
    mem_wb_d.mem_read    = read_raw;
    mem_wb_d.store       = write_raw;
    mem_wb_d.store_addr  = addr;
    mem_wb_d.store_wdata = wdata;
    mem_wb_d.store_wstrb = wstrb;
  end
  edurv32_pipe_reg #(.W($bits(mem_wb_t))) u_mem_wb (.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(ex_mem_valid_o), .payload_i(mem_wb_d), .valid_o(mem_wb_valid_o), .payload_o(mem_wb_o));
endmodule

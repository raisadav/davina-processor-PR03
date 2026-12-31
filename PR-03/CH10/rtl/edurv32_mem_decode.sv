// RTL10-001: decode kelas LOAD/STORE menjadi lebar, tanda, dan status (HDS-MEM-004, 005, 006).
//   size: 0 byte, 1 halfword, 2 word. Opcode lain: semua keluaran nol, bukan urusan blok ini.
module edurv32_mem_decode (
  input  logic [6:0] opcode_i,
  input  logic [2:0] funct3_i,
  output logic       is_load_o,
  output logic       is_store_o,
  output logic [1:0] size_o,
  output logic       load_unsigned_o,
  output logic       supported_o,
  output logic       illegal_o
);
  localparam logic [6:0] OPC_LOAD = 7'b0000011, OPC_STORE = 7'b0100011;
  logic lebar_sah;                                    // funct3[1:0] = log2(jumlah byte); 11 tidak ada di RV32I

  assign is_load_o  = (opcode_i == OPC_LOAD);
  assign is_store_o = (opcode_i == OPC_STORE);
  assign lebar_sah  = (funct3_i[1:0] != 2'b11);

  always_comb begin
    supported_o = 1'b0;
    if (is_load_o)  supported_o = lebar_sah && (funct3_i != 3'b110);   // LWU hanya ada di RV64
    if (is_store_o) supported_o = lebar_sah && !funct3_i[2];           // store tidak punya versi unsigned
  end

  assign illegal_o       = (is_load_o || is_store_o) && !supported_o;
  assign size_o          = supported_o ? funct3_i[1:0] : 2'd0;
  assign load_unsigned_o = supported_o && is_load_o && funct3_i[2];
endmodule

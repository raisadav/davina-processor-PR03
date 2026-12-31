// RTL10-004: keamanan port memori (HDS-MEM-017..021), dinyatakan tanpa oracle. Diperiksa pada tepi naik cek_i.
module mem_path_invariants (
  input logic        cek_i,
  input logic        is_load_i,
  input logic        is_store_i,
  input logic        supported_i,
  input logic [1:0]  size_i,
  input logic [31:0] effective_addr_i,
  input logic [31:0] mem_addr_o,
  input logic        mem_read_o,
  input logic        mem_write_o,
  input logic        access_misaligned_o
);
  task automatic langgar(input string nama);
    $display("FAIL t=%0t invariant %s: load=%b store=%b sup=%b size=%0d EA=%h -> addr=%h read=%b write=%b misaligned=%b", $time, nama, is_load_i, is_store_i, supported_i, size_i, effective_addr_i,
             mem_addr_o, mem_read_o, mem_write_o, access_misaligned_o);
    $fatal(1, "invariant port memori dilanggar");
  endtask
  always @(posedge cek_i) begin
    p_eksklusif : assert (!(mem_read_o && mem_write_o)) else langgar("p_eksklusif");
    p_alamat    : assert (mem_addr_o[1:0] == 2'b00 && mem_addr_o[31:2] == effective_addr_i[31:2]) else langgar("p_alamat");
    p_tahan     : assert (!access_misaligned_o || (!mem_read_o && !mem_write_o)) else langgar("p_tahan");
    p_word      : assert (!(size_i == 2'd2 && effective_addr_i[1:0] != 2'b00) || (!mem_read_o && !mem_write_o)) else langgar("p_word");
    p_half      : assert (!(size_i == 2'd1 && effective_addr_i[0]) || (!mem_read_o && !mem_write_o)) else langgar("p_half");
    p_byte      : assert (!(size_i == 2'd0) || !access_misaligned_o) else langgar("p_byte");
    p_tepat_satu: assert (!(supported_i && (is_load_i ^ is_store_i)) || $onehot({mem_read_o, mem_write_o, access_misaligned_o})) else langgar("p_tepat_satu");
  end
endmodule

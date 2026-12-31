// Tinjauan terbatas: apa yang keluar bila kendali bernilai X (hanya Icarus, 4-state)?
// "tersamar" = keluaran terlihat pasti dan tidak ada tanda galat, jadi defect di hulu bisa tidak terlihat.
module tinjauan_x;
  logic clk = 1'b0, nol = 1'b0;
  always #5 clk = ~clk;
  logic [31:0] y_mask, y_dec, y_mux, imm, hasil;  logic e_mux, e_imm, il_alu, v_dec, i_dec, il_r, b_dec, z, n, c, v;
  logic [2:0]  st_seq, idx;  logic [1:0] st_fsm;  logic [3:0] op;  logic [31:0] oh_r;  logic [4:0] f_r;
  logic le, xe, dn, bs, dn2, val;  logic [3:0] cnt;
  edurv32_mask_unit32        u1 (.a_i(32'hF0F0F0F0), .b_i(32'h0FF00FF0), .op_i(2'bxx), .result_o(y_mask));
  edurv32_decoder #(.N(5))   u2 (.index_i(5'bxxxxx), .enable_i(1'b1), .onehot_o(y_dec));
  edurv32_mux_n #(.WIDTH(32), .SOURCES(4)) u3 (.data_i({4{32'hA5A5A5A5}}), .sel_i(2'bxx), .y_o(y_mux), .error_o(e_mux));
  edurv32_priority_encoder8  u4 (.request_i(8'bx0000001), .index_o(idx), .valid_o(val));
  edurv32_field_router       u5 (.rs1_i(5'd1), .rs2_i(5'd2), .rd_i(5'd3), .sel_i(2'bxx), .field_o(f_r), .onehot_o(oh_r), .illegal_o(il_r));
  edurv32_alu                u6 (.a_i(32'd1), .b_i(32'd2), .operation_i(4'bxxxx), .result_o(hasil), .zero_o(z), .negative_o(n), .carry_o(c), .overflow_o(v), .illegal_o(il_alu));
  edurv32_imm_gen            u7 (.instruction_i(32'hFFF28293), .imm_kind_i(3'bxxx), .imm_o(imm), .illegal_kind_o(e_imm));
  edurv32_alu_decode         u8 (.opcode_i(7'b0110011), .funct3_i(3'b000), .funct7_i(7'bxxxxxxx), .alu_operation_o(op), .operand_b_is_imm_o(b_dec), .valid_o(v_dec), .illegal_o(i_dec));
  // reset tidak pernah diaktifkan: di perangkat keras state awal bisa apa saja
  edurv32_ctrl_seq           u9 (.clk_i(clk), .reset_i(nol), .start_i(nol), .load_complete_i(nol), .execute_complete_i(nol), .load_enable_o(le), .execute_enable_o(xe), .done_o(dn), .state_o(st_seq));
  edurv32_fsm3               ua (.clk_i(clk), .reset_i(nol), .start_i(nol), .complete_i(nol), .ack_i(nol), .busy_o(bs), .done_o(dn2), .state_o(st_fsm));
  edurv32_counter #(.WIDTH(4)) ub (.clk_i(clk), .reset_i(nol), .enable_i(1'b1), .count_o(cnt));
  task lapor(input string nama, input logic samar, input string rinci);
    $display("%-10s %-26s %s", samar ? "TERSAMAR" : "terlihat", nama, rinci);
  endtask
  // Bab 7-10
  logic [31:0] ya, yw, pcx, ma;  logic ia, iw, tb, ib, we, sup, def, ilg, ld, st, ms, mi, mr, mw, mm, xb, xj, xr;  logic [1:0] sz;
  edurv32_branch_compare     uc (.rs1_i(32'd1), .rs2_i(32'd2), .funct3_i(3'bxxx), .taken_o(tb), .illegal_o(ib));
  edurv32_alu_a_select       ud (.rs1_data_i(32'd1), .pc_i(32'd2), .alu_a_sel_i(2'bxx), .alu_a_o(ya), .illegal_o(ia));
  edurv32_wb_select          ue (.alu_result_i(32'd1), .pc_i(32'd2), .imm_i(32'd3), .wb_sel_i(2'bxx), .wb_data_o(yw), .illegal_o(iw));
  edurv32_control_unit       uf (.opcode_i(7'bxxxxxxx), .funct3_i(3'b000), .alu_dec_operation_i(4'd0), .alu_dec_valid_i(1'b0), .alu_dec_illegal_i(1'b0), .imm_kind_o(), .alu_operation_o(), .alu_a_sel_o(), .alu_b_sel_o(), .wb_sel_o(),
                                 .rf_we_o(we), .is_branch_o(xb), .is_jal_o(xj), .is_jalr_o(xr), .supported_o(sup), .deferred_o(def), .illegal_o(ilg));
  edurv32_mem_decode         ug (.opcode_i(7'b0000011), .funct3_i(3'bxxx), .is_load_o(ld), .is_store_o(st), .size_o(sz), .load_unsigned_o(), .supported_o(ms), .illegal_o(mi));
  edurv32_mem_path           uh (.is_load_i(1'b0), .is_store_i(1'b1), .supported_i(1'b1), .size_i(2'd2), .effective_addr_i(32'hxxxxxxxx), .mem_addr_o(ma), .mem_read_o(mr), .mem_write_o(mw), .access_misaligned_o(mm));
  edurv32_pc                 ui (.clk_i(clk), .rst_ni(1'b1), .next_pc_i(pcx + 32'd4), .pc_o(pcx));
  initial begin
    #1;
    lapor("ctrl_seq sebelum tepi", !$isunknown(st_seq), $sformatf("state=%b", st_seq));
    #20;
    lapor("mask_unit32 op=x",       !$isunknown(y_mask),             $sformatf("result=%h", y_mask));
    lapor("decoder index=x",        !$isunknown(y_dec),              $sformatf("onehot=%h", y_dec));
    lapor("mux_n sel=x",            !$isunknown(y_mux) && !e_mux,    $sformatf("y=%h error=%b", y_mux, e_mux));
    lapor("priority request[7]=x",  !$isunknown({idx, val}),         $sformatf("index=%0d valid=%b", idx, val));
    lapor("field_router sel=x",     !$isunknown(f_r) && !il_r,       $sformatf("field=%0d illegal=%b", f_r, il_r));
    lapor("alu operation=x",        !$isunknown(hasil) && !il_alu,   $sformatf("result=%h illegal=%b", hasil, il_alu));
    lapor("imm_gen kind=x",         !$isunknown(imm) && !e_imm,      $sformatf("imm=%h illegal=%b", imm, e_imm));
    lapor("alu_decode funct7=x",    v_dec,                           $sformatf("valid=%b illegal=%b", v_dec, i_dec));
    lapor("ctrl_seq tanpa reset",   !$isunknown(st_seq),             $sformatf("state=%b setelah 2 tepi", st_seq));
    lapor("fsm3 tanpa reset",       !$isunknown(st_fsm),             $sformatf("state=%b setelah 2 tepi", st_fsm));
    lapor("counter tanpa reset",    !$isunknown(cnt),                $sformatf("count=%b setelah 2 tepi", cnt));
    lapor("branch_compare funct3=x", !$isunknown(tb) && !ib,         $sformatf("taken=%b illegal=%b", tb, ib));
    lapor("alu_a_select sel=x",     !$isunknown(ya) && !ia,          $sformatf("a=%h illegal=%b", ya, ia));
    lapor("wb_select sel=x",        !$isunknown(yw) && !iw,          $sformatf("wb=%h illegal=%b", yw, iw));
    lapor("control_unit opcode=x",  !ilg,                            $sformatf("sup/def/ill=%b%b%b rf_we=%b", sup, def, ilg, we));
    lapor("mem_decode funct3=x",    !$isunknown(ms) && !mi,          $sformatf("supported=%b illegal=%b", ms, mi));
    lapor("mem_path alamat=x",      !$isunknown({mw, mm}),           $sformatf("write=%b misaligned=%b", mw, mm));
    lapor("pc tanpa reset",         !$isunknown(pcx),                $sformatf("pc=%h setelah 2 tepi", pcx));
    $finish;
  end
endmodule

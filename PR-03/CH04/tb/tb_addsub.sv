// RTL4-003: lebar 5 diuji habis (int), lebar 32 pada batas (longint). Overflow = hasil matematis di luar jangkauan.
module tb_addsub;
  `include "uji.svh"
  logic [31:0] a, b, r32;
  logic [4:0]  r5;
  logic        sub, c32, v32, c5, v5;
  edurv32_addsub #(.WIDTH(5))  u5  (.a_i(a[4:0]), .b_i(b[4:0]), .subtract_i(sub), .result_o(r5),  .carry_o(c5),  .overflow_o(v5));
  edurv32_addsub #(.WIDTH(32)) u32 (.a_i(a),      .b_i(b),      .subtract_i(sub), .result_o(r32), .carry_o(c32), .overflow_o(v32));

  task automatic cek(input int w, input longint ua, input longint ub, input logic s,
                     input longint r, input logic c, input logic v);
    longint m, sa, sb, matematis, hr;
    logic hc, hv;
    m  = 64'sd1 <<< w;
    sa = (ua >= m / 2) ? ua - m : ua;
    sb = (ub >= m / 2) ? ub - m : ub;
    matematis = s ? sa - sb : sa + sb;
    hv = (matematis < -(m / 2)) || (matematis >= m / 2);
    hc = s ? (ua >= ub) : (ua + ub >= m);          // SUB: 1 = tidak ada borrow
    hr = (s ? ua - ub + m : ua + ub) % m;
    n_cek++;
    if (r != hr || c !== hc || v !== hv)
      gagal($sformatf("W=%0d %s a=%0d b=%0d dapat r=%0d c=%b v=%b harap r=%0d c=%b v=%b", w, s ? "SUB" : "ADD", ua, ub, r, c, v, hr, hc, hv));
  endtask

  logic [31:0] batas [0:8];
  initial begin
    mulai();
    batas[0] = 32'h0000_0000; batas[1] = 32'h0000_0001; batas[2] = 32'h0000_0002;
    batas[3] = 32'h7FFF_FFFF; batas[4] = 32'h8000_0000; batas[5] = 32'hFFFF_FFFE;
    batas[6] = 32'hFFFF_FFFF; batas[7] = 32'hAAAA_AAAA; batas[8] = 32'h5555_5555;
    for (int s = 0; s < 2; s++) begin
      sub = s[0];
      for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) begin
        a = i; b = j; #1;
        cek(5, i, j, sub, longint'({59'b0, r5}), c5, v5);
      end
      for (int i = 0; i < 9; i++) for (int j = 0; j < 9; j++) begin
        a = batas[i]; b = batas[j]; #1;
        cek(32, longint'({32'b0, a}), longint'({32'b0, b}), sub, longint'({32'b0, r32}), c32, v32);
      end
      for (int k = 0; k < 500; k++) begin
        a = acak(); b = acak(); #1;
        cek(32, longint'({32'b0, a}), longint'({32'b0, b}), sub, longint'({32'b0, r32}), c32, v32);
      end
    end
    lulus("RTL4-003");
  end
endmodule

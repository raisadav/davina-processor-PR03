# Release candidate ALU EduRV-32, revisi 1.0

| Syarat (Tabel 4.16) | Status | Bukti |
|---|---|---|
| HDS | DONE | [HDS-ALU](../requirements/HDS.md) |
| Model acuan independen | DONE | [alu_model.py](../CH04/model/alu_model.py); 14 uji unit bernilai tangan di NB4-002 ([csv](../evidence/chapter04/NB4-002_uji_unit.csv)) |
| RTL lengkap tanpa state tak sengaja | DONE | [edurv32_alu.sv](../CH04/rtl/edurv32_alu.sv), Yosys tanpa latch |
| Uji terarah | DONE | 9 x 9 nilai batas untuk semua 16 kode, 32 jarak geser |
| Uji acak | DONE | 200 per kode, seed 4905 |
| Uji kode ilegal | DONE | A..F, hasil aman |
| Invariant | DONE | [edurv32_alu_invariants.sv](../CH04/assertions/edurv32_alu_invariants.sv), dua simulator |
| Kampanye defect | DONE | 8 dari 8 mutan wajib tertangkap |
| Sintesis | DONE, generik saja | bagian 3 di [RTL4-005.log](../evidence/chapter04/RTL4-005.log) |
| Manifest bukti | DONE, nomor commit OPEN | [manifest.csv](../evidence/chapter04/manifest.csv) |
| Reproduksi rekan | OPEN | butuh orang dan komputer lain |

**Batasan yang diketahui:** belum ada STA, area, atau daya; struktur adder ditentukan alat sintesis; ALU tidak memunculkan trap.

Karena reproduksi rekan masih OPEN, statusnya *release candidate*, belum rilis.

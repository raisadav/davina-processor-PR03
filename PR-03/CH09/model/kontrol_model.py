"""Oracle kata kontrol Bab 9: satu baris tabel per kelas opcode (Tabel 9.3, 9.6, 9.7), bukan salinan case RTL.

Pakai: python3 CH09/model/kontrol_model.py <berkas>      semua opcode x funct3 x hasil decode aritmetika
"""
import pathlib, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH06/model", "CH05/model", "CH04/model")]
from decode_model import OP, OP_IMM, LOAD, STORE, BRANCH, LUI, AUIPC, JAL, JALR, JENIS

MISC_MEM, SYSTEM = 0x0F, 0x73
#          kelas      imm  A  B  WB we  alur    syarat supported
TABEL = {OP:       ("OP",       "I", 0, 0, 0, 1, None,     "aritmetika"),
         OP_IMM:   ("OP-IMM",   "I", 0, 1, 0, 1, None,     "aritmetika"),
         LUI:      ("LUI",      "U", 0, 0, 2, 1, None,     "selalu"),
         AUIPC:    ("AUIPC",    "U", 1, 1, 0, 1, None,     "selalu"),
         JAL:      ("JAL",      "J", 0, 0, 1, 1, "jal",    "selalu"),
         JALR:     ("JALR",     "I", 0, 0, 1, 1, "jalr",   {0}),
         BRANCH:   ("BRANCH",   "B", 0, 0, 0, 0, "branch", {0, 1, 4, 5, 6, 7}),
         LOAD:     ("LOAD",     "I", 0, 0, 0, 0, None,     "tunda"),
         STORE:    ("STORE",    "S", 0, 0, 0, 0, None,     "tunda"),
         MISC_MEM: ("MISC-MEM", "I", 0, 0, 0, 0, None,     "tunda"),
         SYSTEM:   ("SYSTEM",   "I", 0, 0, 0, 0, None,     "tunda")}
URUT = [("imm_kind", 3), ("alu_operation", 4), ("alu_a_sel", 2), ("alu_b_sel", 1), ("wb_sel", 2), ("rf_we", 1), ("is_branch", 1), ("is_jal", 1), ("is_jalr", 1), ("supported", 1), ("deferred", 1), ("illegal", 1)]


def kontrol(opcode, f3, dec_valid=0, dec_ilegal=0, dec_op=0):
    r = {n: 0 for n, _ in URUT}
    if opcode not in TABEL:
        return r | dict(illegal=1), "tidak dikenal"
    kelas, imm, a, b, wb, we, alur, syarat = TABEL[opcode]
    r["imm_kind"] = JENIS[imm]
    if syarat == "tunda":
        return r | dict(deferred=1), kelas
    sah = bool(dec_valid and not dec_ilegal) if syarat == "aritmetika" else syarat == "selalu" or f3 in syarat
    r["alu_b_sel"] = b                                     # rute B kelas OP-IMM tetap terlihat walau instruksinya cacat
    if not sah:
        return r | dict(illegal=1), kelas
    r.update(alu_a_sel=a, wb_sel=wb, rf_we=we, supported=1, alu_operation=dec_op if syarat == "aritmetika" else 0)
    if alur:
        r["is_" + alur] = 1
    return r, kelas


def kemas(r):
    """Kata kontrol 19 bit untuk vektor."""
    w = 0
    for n, lebar in URUT:
        w = (w << lebar) | r[n]
    return w


if __name__ == "__main__":
    j = 0
    with open(sys.argv[1], "w", newline="\n") as f:
        for opc in range(128):
            for f3 in range(8):
                for v in range(2):
                    for il in range(2):
                        for op in (0, 1, 6, 9):
                            r, k = kontrol(opc, f3, v, il, op)
                            f.write(f"{opc:02x} {f3} {op:x} {v}{il} {kemas(r):06x} {k.replace(' ', '-')}\n"); j += 1
    print(f"{j} vektor -> {sys.argv[1]} (habis, tanpa angka acak)")

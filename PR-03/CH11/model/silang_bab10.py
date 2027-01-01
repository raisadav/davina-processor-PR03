"""Model arsitektur Bab 11 lawan model Bab 10: dua program yang ditulis terpisah harus memberi jejak yang sama."""
import pathlib, sys
A = pathlib.Path(__file__).resolve().parents[2]; sys.path[:0] = [str(A / "CH11/model"), str(A / "CH10/model")]
import arsitektur as a, memori_model as m
beda=0;n=0
for p in a.ABC+a.TERARAH+a.BERHENTI+[a.DEMO]+[a.acak_program(s,salah=s%3==0) for s in range(3000)]:
    j,k=p.jalankan(0); c=m.IntiMemori(a.Keadaan(p.x,p.m).m); c.r.update({i:v for i,v in enumerate(a.Keadaan(p.x,p.m).x)})
    for h in j:
        g=c.langkah(h["w"]); n+=1
        s="TARGET_MISALIGNED" if g["misaligned"] and not g["ill"] else "ACCESS_MISALIGNED" if g["tolak"] else "SUPPORTED" if g["sup"] else "DEFERRED" if g["dfr"] else "ILLEGAL"
        if (s,g["pc"],g["tulis"],g["baca"],g["tulis_mem"],c.pc)!=(h["status"],h["pc"],h["rd_we"],h["baca"],h["tulis"],h["next"]) or (h["rd_we"] and h["data"]!=g["wb"]) or (h["tulis"] and (h["strb"],h["wdata"])!=(g["wstrb"],g["wdata"])): beda+=1; print(p.nama,h,s)
    assert c.m==k.m
print("silang dengan model Bab 10:",n,"langkah,",beda,"beda")
j,k=a.DEMO.jalankan(0); print([a.s32(k.word(0x100+4*i)) for i in range(6)], len(j))
for p in a.ABC: print(p.nama,[hex(h["pc"]) for h in p.jalankan(0)[0]], p.jalankan(0)[1].x[:8])

"""Coverage dihitung dari vektor yang benar-benar dimainkan testbench (penyebut = ruang yang mungkin)."""
import csv, glob, collections as C
E="evidence/"
def baca(p): return [l.split() for l in open(E+p) if l.strip() and l[0]!="#"]
R=[]
def t(bab,b,n): R.append((bab,b,str(n))); print(bab,"|",b,"|",n)
s32=lambda x:x-(1<<32) if x>>31 else x
# Bab 4 ALU
v=baca("chapter04/ALU_vektor.txt"); print("alu",len(v),v[0])
ops=C.Counter(int(x[2],16) for x in v); t(4,"Kode operasi ALU: sah / ilegal",f"{sum(o<10 for o in ops)} dari 10 / {sum(o>9 for o in ops)} dari 6")
t(4,"Vektor per operasi: paling sedikit / paling banyak",f"{min(ops.values())} / {max(ops.values())}")
sh=[{int(x[1],16)&31 for x in v if int(x[2],16)==o} for o in (5,6,7)]; t(4,"Shift amount SLL / SRL / SRA"," / ".join(f"{len(a)} dari 32" for a in sh))
co=C.Counter((x[6],x[7]) for x in v if int(x[2],16) in (0,1)); print(co)
for nm,o in (("ADD",0),("SUB",1)):
    c=C.Counter(x[6]+x[7] for x in v if int(x[2],16)==o); t(4,f"{nm}: carry,overflow = 00 / 01 / 10 / 11"," / ".join(str(c[k]) for k in ("00","01","10","11")))
    d={(int(x[0],16)>>31,int(x[1],16)>>31) for x in v if int(x[2],16)==o}; t(4,f"{nm}: gabungan tanda operand A,B",f"{len(d)} dari 4")
for nm,o in (("SLT",8),("SLTU",9)):
    f=[(s32(int(x[0],16)),s32(int(x[1],16))) if o==8 else (int(x[0],16),int(x[1],16)) for x in v if int(x[2],16)==o]
    t(4,f"{nm}: lebih kecil / sama / lebih besar",f"{sum(a<b for a,b in f)} / {sum(a==b for a,b in f)} / {sum(a>b for a,b in f)}")
# Bab 5
v=baca("chapter05/RTL5-004_vektor.txt"); print("rf",len(v),v[1])
t(5,"Alamat baca port 1 / port 2 / alamat tulis",f"{len({x[3] for x in v})} / {len({x[4] for x in v})} / {len({x[1] for x in v if x[0]=='1'})} dari 32")
t(5,"write enable aktif / mati",f"{sum(x[0]=='1' for x in v)} / {sum(x[0]=='0' for x in v)}")
t(5,"Percobaan menulis x0",sum(x[0]=='1' and int(x[1],16)==0 for x in v))
t(5,"Baca-tulis alamat sama: port 1 / port 2",f"{sum(x[0]=='1' and x[1]==x[3] for x in v)} / {sum(x[0]=='1' and x[1]==x[4] for x in v)}")
t(5,"Dua port membaca alamat yang sama",sum(x[3]==x[4] for x in v))
v=[x for x in baca("chapter05/RTL5-005_vektor.txt") if x[-1]!="init"]
t(5,"Slice: operasi ALU / rs1 / rs2",f"{len({x[5] for x in v if int(x[5],16)<10})} dari 10 / {len({x[3] for x in v})} dari 32 / {len({x[4] for x in v})} dari 32")
# Bab 6
v=baca("chapter06/RTL6-001_vektor.txt")
for i,n in ((2,"rd"),(4,"rs1"),(5,"rs2")): t(6,f"{n}: indeks register yang muncul",f"{len({x[i] for x in v})} dari 32")
v=baca("chapter06/RTL6-002_vektor.txt"); lo=dict(I=-2048,S=-2048,B=-4096,U=-(1<<31),J=-(1<<20)); hi=dict(I=2047,S=2047,B=4094,U=(1<<31)-4096,J=(1<<20)-2)
print(sorted({(x[1],x[4].split(':')[0]) for x in v}))
for f in "ISBUJ":
    a=[s32(int(x[2],16)) for x in v if x[4].split(":")[0].split("-")[0]==f and x[3]=="0"]
    t(6,f"Immediate {f}: negatif / nol / positif",f"{sum(z<0 for z in a)} / {sum(z==0 for z in a)} / {sum(z>0 for z in a)}"); t(6,f"Immediate {f}: minimum / maksimum","ya / ya" if a and min(a)==lo[f] and max(a)==hi[f] else f"{min(a,default=None)} / {max(a,default=None)}")
for n,i in (("OP","RTL6-003"),("OP-IMM","RTL6-004")):
    d=list(csv.DictReader(open(glob.glob(E+f"chapter06/{i}_matriks.csv")[0]))); print(list(d[0].items()))
v=[x for x in baca("chapter06/RTL6-005_vektor.txt") if x[-1]!="init"]; print(v[0])
t(6,"Slice: instruksi berbeda",len({x[3] for x in v}))
csv.writer(open("evidence/coverage_hari1.csv","w",newline="")).writerows(R)

# Panduan Persiapan WBS Processor Design (Hari 1-4)

Peserta: **Davina, PR-03**. Sumber: WBS YEKVO R1 dan buku *AI-Assisted RISC-V Processor Engineering, Part I*.

## 1. Apa saja yang harus siap

WBS halaman 1 menulis: "Colab, toolchain, model dan RTL baseline harus siap sebelum mulai."

| Yang diminta | Artinya | Kondisi di laptop ini |
|---|---|---|
| **Toolchain** | Program untuk simulasi, sintesis, dan membuat kode RISC-V | **Siap.** Semua ada di image Docker `hpretl/iic-osic-tools`, tidak perlu instal lagi |
| **Colab** | Tempat menjalankan notebook Python lewat browser | Tidak diinstal, cukup akun Google. Buku sendiri memakai Python/Jupyter dan tidak menyebut Colab |
| **Model baseline** | Program Python yang menghitung hasil yang *seharusnya* (disebut oracle) | Dibuat per bab. Contoh awalnya ada di buku, lihat bagian 6 |
| **RTL baseline** | File SystemVerilog dari bab sebelumnya yang sudah lulus uji | Dimulai dari nol di Bab 0, lalu bertambah tiap bab, lihat bagian 6 |
| **Board FPGA** (Hari 4) | Papan fisik untuk bukti gate P1 | **Belum ada kejelasan.** Tanyakan ke atasan, lihat bagian 8 |

Tool per hari:

| Tool | Gunanya | Hari |
|---|---|---|
| Python, pytest, Jupyter | Model dan oracle | 1-4 |
| Icarus Verilog (`iverilog`, `vvp`) | Simulasi RTL | 1-4 |
| GTKWave | Melihat gelombang sinyal saat mencari penyebab FAIL | 1-4 |
| Verilator | Lint, dan simulasi alternatif | 1-4 |
| Yosys | Sintesis RTL menjadi gerbang logika | 1-4 |
| Git | Riwayat versi | 1-4 |
| GNU RISC-V dan Spike | Membuat machine code dan menjalankannya di simulator ISA | akhir Hari 1 sampai 4 |
| SymbiYosys | Pembuktian formal (pelengkap) | 3-4 |
| nextpnr dan ecppack/icepack | Place and route sampai bitstream, khusus FPGA Lattice | 4 |

## 2. Cek kesiapan (kurang dari 1 menit)

1. Buka **Docker Desktop**, tunggu sampai muncul "Engine running".
2. Buka PowerShell, masuk ke folder ini:

```powershell
cd "E:\AAA MAGANGHUB\DESIGN CHIP\PR-03"
```

3. Jalankan pengecekan:

```powershell
.\lab cek
```

Hasil yang benar adalah baris terakhir `HASIL: SIAP - semua cek lulus`. Versi semua tool ikut tersimpan di `evidence\00_lingkungan.txt`. WBS memang meminta bukti versi ini.

RAM laptop ini 8 GB, jadi tutup aplikasi berat (Chrome dengan banyak tab, dan sebagainya) selama memakai Docker.

## 3. Cara memakai lab

Semua perintah dijalankan dari folder PR-03. File tetap tersimpan di laptop walaupun lab ditutup.

| Perintah | Fungsi | Cara berhenti |
|---|---|---|
| `.\lab` | Terminal Linux berisi semua tool. Bisa juga klik dua kali `lab.bat` | ketik `exit` |
| `.\lab cek` | Pengecekan pada bagian 2 | selesai sendiri |
| `.\lab jupyter` | Notebook di <http://127.0.0.1:8888/lab> | `Ctrl+C`, lalu `y` |
| `.\lab wave` | Desktop untuk GTKWave di <http://localhost:8080/?password=abc123> | `Ctrl+C` |

Tulis kode di VS Code seperti biasa (buka folder PR-03), lalu jalankan di terminal `.\lab`. Di dalam lab, folder PR-03 bernama `/foss/designs`.

**Pola kerja yang dipakai di semua bab** (contoh dengan nama file Bab 0):

```bash
cd /foss/designs/CH00
mkdir -p build
iverilog -g2012 -Wall -o build/simv rtl/and_gate.sv tb/and_gate_tb.sv
vvp build/simv
```

Menyimpan hasilnya sebagai bukti:

```bash
mkdir -p ../evidence/CH00
vvp build/simv 2>&1 | tee ../evidence/CH00/01_baseline_pass.log
```

**Melihat waveform.** Tambahkan dua baris ini di awal blok `initial` testbench, lalu simulasikan ulang:

```systemverilog
$dumpfile("build/wave.vcd");
$dumpvars(0, and_gate_tb);
```

Jalankan `.\lab wave`, buka alamatnya di browser, buka terminal di desktop itu, lalu:

```bash
gtkwave /foss/designs/CH00/build/wave.vcd
```

Waveform dipakai untuk mencari penyebab FAIL. Bukti lulus tetap dari testbench yang memeriksa sendiri (buku 0.6.1).

**Membuat machine code RISC-V** (mulai Bab 6):

```bash
riscv64-unknown-elf-as -march=rv32i -mabi=ilp32 -o prog.o prog.S
riscv64-unknown-elf-objdump -d -M no-aliases prog.o
```

Awalan `riscv64-` memang benar untuk RV32 selama `-march=rv32i -mabi=ilp32` ditulis (Lampiran A.12).

## 4. Google Colab

Gunakan Colab untuk notebook Python, atau sebagai cadangan kalau Docker bermasalah.

1. Buka <https://colab.research.google.com> dan masuk dengan akun Google.
2. Pilih **File > Upload notebook**, lalu unggah `tools\cek_colab.ipynb`.
3. Pilih **Runtime > Run all**. Hasil yang benar: `NOTEBOOK SIAP`.
4. Setelah selesai mengerjakan sebuah notebook, unduh lewat **File > Download > Download .ipynb**, lalu simpan ke `CHxx\notebook\`.

Hal yang perlu diingat:

- Isi Colab hilang setiap runtime baru, termasuk Icarus. Sel pertama notebook di atas memasangnya kembali.
- Versi tool di Colab berbeda dari Docker, jadi catat versi yang dipakai pada setiap bukti.
- Jangan unggah PDF buku atau WBS ke Colab/Drive yang dibagikan. Buku itu berhak cipta.

## 5. Git

Pengumpulan memakai repo pribadi `raisadav/davina-processor-PR03` (privat), dari folder `DESIGN CHIP\davina-processor-PR03`. Isi folder ini disalin ke `PR-03/` di repo itu. Status dan bukti tiap hari ada di `evidence/davina/day-NN/`: `index.md` dan `manifest.json`.

## 6. Model dan RTL baseline

Tidak ada file baseline yang ikut bersama buku atau WBS. Yang ada adalah listing kode di dalam buku. Tiap bab memakai hasil bab sebelumnya, jadi Hari 2 baru bisa dimulai jika RTL Hari 1 sudah lulus uji.

Nomor di bawah adalah **halaman tercetak**. Untuk halaman di PDF, tambahkan 32.

| Hari | Bab | Listing RTL di buku (awalan `edurv32_`) | Model Python |
|---|---|---|---|
| 1 | 0 | `and_gate` dan testbench (17) | - |
| 1 | 1 | `logic_unit` (41), testbench (42) | 44 |
| 1 | 2 | `mux2_32` (58), `decoder` (60), `compare_u32` (62) | 71 |
| 1 | 3 | `reg32` (88), `counter` (93), `sync2` (97) | 109 |
| 1 | 4 | `full_adder` (121), `alu` (130) | 133 |
| 1 | 5 | `regfile` (161), testbench (163), `regfile_sva` (166), `rf_alu_slice` (170) | 160 |
| 1 | 6 | `instruction_fields` (194), `imm_gen` (195), `alu_decode` (198) | 200 |
| 2 | 7 | `pc`, `branch_compare` (237), `control_flow` (238), `control_decode` (240) | 235 |
| 2 | 8 | `datapath_select` (278), `single_cycle_datapath` (279) | 277 |
| 2 | 9 | `control_unit` (328) | 326 |
| 2 | 10 | `mem_decode` (383), `load_unit` (385), `store_unit` (386), `mem_path` (387) | 382 |
| 3 | 11 | `imem_model`, `dmem_model` (431), `commit_compose` (432), `singlecycle_core` (433) | 428 |
| 3 | 13 | `mc_controller` (503), `mc_state` (505) | 502 |
| 3 | 14 | `pipe_reg` (558). Sisanya dirancang sendiri | 557 |
| 4 | 15-16 | Hanya potongan ilustrasi, bukan modul utuh (609-610, 650-651). Dirancang dari HDS | 608, 652 |
| 4 | 17 | `core`, hanya kerangka top-level (690) | 696 |
| 4 | 18 | Tidak ada, dirancang sendiri | dibuat sendiri |

Bab 12 berisi dokumentasi, tanpa RTL baru.

> **Jangan copy-paste kode dari PDF.** Urutan barisnya teracak. Contohnya di halaman 17, `b_i;` terlepas dari baris `assign y_o = a_i &`. Lihat halaman aslinya, lalu ketik ulang.

## 7. Struktur folder pengumpulan

Sudah dibuat sesuai "Aturan pengumpulan" WBS halaman 7:

| Folder | Isi wajib |
|---|---|
| `CH00` ... `CH18` | Jawaban latihan, prediksi, notebook, model, RTL, testbench, confidence check |
| `requirements` | Kontrak interface, HDS, decision record, change control, progress baseline |
| `evidence` | Command, versi, hash, waveform, log, assertion, coverage, bukti PASS / FAIL / PASS |
| `final` | Ledger P0/P1, release evidence, demonstrasi, daftar OPEN/NOT RUN |

Subfolder `rtl`, `tb`, `model`, `notebook` di tiap bab hanya usulan supaya rapi.

Aturan WBS yang mudah terlewat:

- Setiap latihan harus punya status dan bukti. Yang belum selesai ditulis **OPEN** atau **NOT RUN**.
- Prediksi ditulis **sebelum** simulasi dijalankan.
- AI boleh membantu, tetapi prediksi dan validasi harus independen. Demonstrasi (10 poin) menuntut Davina menjawab kasus baru **tanpa AI**.
- Kalau AI dipakai, buku meminta catatan `ai_review` (0.9.1).
- P1 tetap **OPEN** tanpa bukti board fisik, walaupun semua simulasi lulus.

## 8. Tanyakan ke atasan sebelum Hari 1

1. Apakah ada Colab, repositori, atau RTL baseline resmi? WBS menyebutnya tetapi tidak memberi tautan.
2. Board FPGA apa yang dipakai di Hari 4, dan siapa yang memegangnya? Buku sengaja tidak menentukan board maupun nomor pin. Board Xilinx atau Intel butuh software lain (Vivado atau Quartus) yang besar, jadi perlu diketahui lebih awal.
3. Dikumpulkan ke mana, dalam bentuk apa (ZIP, Git, Drive), dan kapan batas waktunya? WBS tidak menyebutkannya.

## 9. Kalau ada masalah

| Gejala | Solusi |
|---|---|
| `Docker belum jalan` | Buka Docker Desktop, tunggu "Engine running", ulangi |
| `lab` tidak dikenali | Pakai `.\lab`, dan pastikan sedang berada di folder PR-03 |
| `port is already allocated` | Lab jupyter/wave lain masih terbuka. Tutup dulu dengan `Ctrl+C` |
| Laptop sangat lambat | Tutup `.\lab wave` bila tidak dipakai, dan tutup aplikasi lain |
| `cannot execute` atau muncul `\r` | File `.sh` tersimpan dengan akhir baris Windows. Di VS Code ubah CRLF menjadi LF |

**Pindah ke laptop lain.** Pasang [Docker Desktop](https://www.docker.com/products/docker-desktop/), salin folder PR-03, lalu unduh image yang sama persis (memakai sekitar 17 GB disk):

```powershell
docker pull hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19
```

```powershell
docker tag hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19 hpretl/iic-osic-tools:latest
```

**Tanpa Docker** (cara di buku 0.4.1, lewat Ubuntu/WSL):

```bash
sudo apt update
sudo apt install -y git make python3 python3-pip iverilog gtkwave yosys
```

Untuk Hari 2 ke atas masih perlu ditambah Verilator, toolchain RISC-V, dan Spike. Cara ini belum diuji di laptop ini.

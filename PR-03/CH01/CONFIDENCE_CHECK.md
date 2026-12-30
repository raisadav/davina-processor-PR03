# Confidence check Bab 01: bit menjadi perangkat keras

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa ada daerah tegangan tanpa arti pasti | Di antara VIL dan VIH penerima tidak dijamin membaca 0 atau 1. Daerah ini memisahkan kedua level terhadap derau dan variasi. | [ ] |
| 2 | menghitung noise margin rendah dan tinggi | NML = VIL - VOL, NMH = VOH - VIH. Pada contoh buku keduanya 0,4 V. | [ ] |
| 3 | mengubah nilai 32 bit antara biner dan heksadesimal dengan tepat | Empat bit menjadi satu digit hex. 0x003100B3 = 0000 0000 0011 0001 0000 0000 1011 0011. | [ ] |
| 4 | membaca satu pola bit sebagai unsigned dan two's complement | 11110011: unsigned 243, signed 243 - 256 = -13. | [x] |
| 5 | menyebutkan rentang unsigned dan signed vektor n bit | Unsigned 0 sampai 2^n - 1; signed -2^(n-1) sampai 2^(n-1) - 1. | [ ] |
| 6 | menjelaskan wraparound tanpa langsung menyebutnya defect | Hasil n bit selalu modulo 2^n. Itu defect hanya bila kontrak mengharapkan nilai yang lebih lebar. | [ ] |
| 7 | menurunkan persamaan Boolean dan tabel kebenaran dari kalimat | "Boleh jalan bila aktif, tidak reset, tidak ilegal" menjadi E AND NOT R AND NOT I; bernilai 1 hanya di 1,0,0. | [ ] |
| 8 | mengenali tanda AND, OR, XOR, NOT | AND: semua 1. OR: ada 1. XOR: berbeda. NOT: dibalik. | [ ] |
| 9 | menulis modul kombinasional lengkap tanpa state tak sengaja | Semua keluaran diberi nilai di setiap jalur, misalnya default di awal `always_comb`. Yosys memastikan tidak ada latch. | [ ] |
| 10 | menemukan ambiguitas lebar dan signedness pada ekspresi pendek | Periksa lebar konteks, konstanta tanpa ukuran, dan operand unsigned yang membuat seluruh ekspresi unsigned. Lima contohnya ada di RTL01-003. | [ ] |
| 11 | menulis testbench habis untuk fungsi Boolean dua masukan | Empat kombinasi, harapan dari literal tabel, berhenti di kegagalan pertama. | [ ] |
| 12 | memasang defect Boolean yang masuk akal dan menunjukkan PASS-FAIL-PASS | XOR ditulis sebagai OR: gagal hanya di 1,1. Lihat RTL01-001.log. | [ ] |
| 13 | menjelaskan mengapa waveform yang tampak benar lebih lemah dari pembandingan otomatis | Pembandingan memeriksa semua nilai, bisa diulang, dan punya kode keluar. Mata tidak. | [ ] |
| 14 | mengambil field kata 32 bit dengan mask dan geser | `(kata >> lo) & mask(hi - lo + 1)`. | [ ] |
| 15 | menjelaskan mengapa model acuan diturunkan terpisah dari RTL | Model yang menyalin RTL ikut menyalin bug-nya, jadi keduanya sepakat pada jawaban salah. | [ ] |
| 16 | meninjau penjelasan AI untuk asumsi lebar, signedness, atau arti bit | Minta lebar tiap operand dan siapa yang menentukan signed, lalu uji nilai batas. | [ ] |
| 17 | menyatakan apa yang dibuktikan Bab 1 dan apa yang tidak | Terbukti: fungsi blok kecil pada vektor yang diuji. Tidak terbukti: timing, daya, level tegangan nyata, eksekusi instruksi. | [ ] |

Jumlah: 17 pernyataan. Status: OPEN sampai kolom Davina terisi.

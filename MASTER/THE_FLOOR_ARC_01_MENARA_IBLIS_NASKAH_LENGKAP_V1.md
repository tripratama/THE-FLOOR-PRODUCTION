# THE FLOOR — ARC 1: MENARA IBLIS
## Naskah lengkap versi remake · V1.2 · AUDIT DRAFT REVIEW
12 episode × 12 scene × 30 detik = 144 scene = 72 menit cerita. Opening standar 90 detik per episode di antara S01 dan S02; total tayang 7 menit 30 detik per episode, 90 menit seluruh arc (tanpa credit tambahan). Opening diproduksi satu kali, tidak masuk hitungan 144 scene. Landscape 16:9, 1280×720, target 24 fps / 720 frame per scene. Naskah baru untuk calon remake, bukan perintah mengedit klip lama; belum disetujui sebagai canon produksi, belum diunggah ke GitHub. Jangan otomatis regenerasi klip lama/LOCKED.

### Cara membaca dan menjalankan
- Setiap scene mempunyai tiga jendela waktu lokal 00–10, 10–20, 20–30 detik. Dialog ditulis urutan pembicara: **Nama (ekspresi) 「ucapan Jepang」 / “subtitle Indonesia”**. Hanya Jepang yang diucapkan; ekspresi, label dan subtitle tidak dibacakan. Ucapan pendek umumnya 1–3 detik per giliran; seruan jurus lengkap dapat memerlukan sekitar 4–6 detik (perkiraan, bukan hasil ukur). Letakkan seruan selama anticipation/awal gerak pada jendela yang sama; jangan menunda serangan sampai seluruh dialog selesai bila aksi dapat berlangsung bersamaan. Subtitle panjang boleh dua baris tanpa mengubah wording. Beri ruang respons, napas, tatapan, aksi. Bila adegan dialog punya beberapa giliran di satu jendela, baca berurutan natural, tidak berlebihan. Jangan mengisi ruang hening dengan dialog tambahan. Timebox ini adalah target editorial, bukan hasil ukur rekaman; uji take nyata sebelum final, jangan dipercepat sampai tidak natural.
- Setiap scene mulai dari kondisi akhir scene sebelumnya. Saat ada cut yang ditulis (mis. transisi lokasi, parallel action, flashback), start frame menetapkan kontinuitas, lalu cut jelas ke lokasi/waktu yang ditunjuk. Tidak perlu meniru pose terus-menerus. Setiap scene berhenti di aksi/reaksi yang tertulis pada jendela terakhir; ekstrak frame terakhir setelah QC.
- Satu klip standalone tepat 30,000 detik, tidak memakai extension/previous_video. PORTABLE_IMAGE_MODE; zero video inputs. Start frame PNG/JPG dari scene disetujui, crop karakter resmi (full-body/composite skala), graphic reference anime 2D E01S06 versi awal sebelum remake ini (hanya grafik, bukan aksi, dialog, aset/naskah canon lama). S01 episode pertama memakai anchor lokasi/desain; S01 episode selanjutnya memakai akhir S12 episode sebelumnya. Apabila naskah memerintahkan cut/time skip/parallel action, anchor menjaga identitas dan kontinuitas sumber, tidak memaksakan perpindahan tubuh dari pose lama ke lokasi baru tanpa cut. Jika error, Lightweight 3-Image Fallback: proyek klip baru, tepat tiga gambar (start frame ringan, composite karakter relevan, graphic ref). Tidak retry otomatis; cek hasil/job sebelum izin baru. Jangan upload video lama sebagai input generator. Referensi video hanya studi di luar generator. Tidak perlu storyboard gambar.
- Clean plate: render tanpa teks terbakar, logo/subtitle/name card/ending ditambahkan lewat overlay tajam setelah generate. Name card debut hanya sekali saat pertama terlihat jelas; tidak ulang pada flashback, scene atau akun baru. Episode title boleh overlay singkat pada S02 sesudah opening (bila tidak bertabrakan dengan name card/subtitle), tanpa menambah durasi; S01 adalah cold open dan tidak diulang sesudah opening; S12 setiap episode E01–E11 overlay TO BE CONTINUED di 2–3 detik terakhir. E12 penutup END OF ARC I di akhir; bukan cliffhanger palsu. Overlay bukan dialog.
- AUDIO ISOLATION LOCK + SILENT REFERENCE INPUT LOCK: semua dialog Jepang, SFX, ambience dan soundtrack original baru khusus target scene; jangan salin audio/subtitle/voice line dari scene lain. Suara Jin tetap pria dewasa muda, bukan anak atau orang tua; voice identity konsisten lewat voice reference terpisah hanya jika didukung (jangan memasukkan video bersuara). Jika tidak, gunakan deskripsi suara fallback dan tandai keterbatasan. Subtitle Indonesia literal sesuai baris, sinkron onset/akhir ucapan; tidak subtitle untuk aksi tanpa ucapan. Utamakan dialog, musik merendah saat bicara. Tidak ada pengulangan dialog/skill tak tertulis. Jika visual benar dan audio salah, koreksi audio terpisah. QC contact sheet per 1 detik, cek ucapan per baris, audio stream, subtitle, frame awal/akhir, identitas, luka, senjata dan durasi; PASS/PARTIAL/UNVERIFIED, LOCKED hanya setelah persetujuan.
- Visual referensi E01S06 lama: anime 2D cel-shading, kepala putih matte, proporsi tubuh ramping dewasa (Jin sekitar 175 cm, kepala sekitar 1/6 tinggi; jangan chibi/boneka/3D plastik), wajah/ekspresi jelas, mantel panjang sesuai character sheet resmi, Jin mata merah, ikat kepala dan syal merah, warna setiap karakter berbeda. Pertarungan cepat, adu senjata dominan, tendangan/footwork sebagai aksen; kamera tracking rendah, orbit/parallax, whip pan, crane/push-in seperlunya. Geografi aksi terbaca, jangan semua slow motion, jangan tangan/senjata berubah atau teleport. Benturan menghasilkan recoil, debu, percikan, luka dan darah stylized untuk sayatan/luka terbuka; benturan tumpul dapat berupa memar dan rasa sakit tanpa darah terbuka. Jangan paksa luka pada tangkisan bersih. Tinggi, penutup mata, warna pakaian dan geometri senjata mengikuti desain resmi masing-masing; jangan mirror frame sampai sisi luka/penutup mata berubah. Jika Jin benar-benar membunuh lawan, tebasan penentu siluet kepala atau tubuh; tanpa close-up gore berlebihan. Tidak semua kemenangan harus membunuh.
- Semua karakter memakai aura hanya selama fight aktif, bukan hanya karena emosi, berdiri atau flashback. Aura Jin hitam arang/abu asap; Rai emas-oker, Vorgan ungu gelap, Baro perak abu, Sena biru elektrik, Goro jingga, Lila sian, Zarek abu-ungu, Rakan hijau lumut, Brakka merah bata, Kairn teal gelap, Zerath indigo-perak, Dargus olive-kuningan, Gazan merah gelap/gunmetal. Mira/Orvak non-fight tetap OFF. Aura OFF begitu duel berakhir; efek lingkungan bukan aura. Sebelum E04, aura Jin visual saja, bukan kekuatan fisik.
- Prioritas naskah baru: naskah ini menggantikan cerita lama 30 lantai, 5 jurus Jin, jadwal debut serta urutan lama, bukan mengubah metode produksi/LOCKED lama. Hanya Arc 1. KARA menyerang desa untuk membuka segel yang disembunyikan Rai. Menara asli benteng energi, Vorgan ingin mengaktifkannya dengan korban hidup pada fajar. Enam lantai bawah adalah pos kontrol berurutan; pengunci akses tiap lantai harus dibuka manual sebelum naik, bukan wajib membunuh penjaganya. Inti memiliki cadangan energi lama untuk membangunkan menara dan menggerakkan mekanisme, tetapi penarikan energi kehidupan tawanan secara massal baru dijadwalkan saat matahari terbit. Inti tetap menyimpan energi sampai dimatikan dari konsol L7. Jalur servis L5 adalah lorong turun panjang menuju kaki menara, termasuk landasan dan tangga untuk tawanan terluka. Fase bahaya berbeda: (1) L6 dapat menutup gerbang dari jauh hingga kendali remote diputus E09S06; (2) setelah itu benturan di L6 hanya dapat mengguncang penyangga keselamatan secara fisik, bukan mengaktifkan remote lagi (E10S02–06); (3) lonjakan cadangan energi inti L7 dapat mengguncang terowongan bagian luar (E11S09–E12S03), bukan membuka kembali remote. Rombongan pertama sudah keluar lebih awal; rombongan terakhir yang membawa orang terluka butuh waktu lebih lama. Menara tetap berdiri tidak aktif setelah akhir. Kekuatan Vorgan bukan tiruan lima jurus Jin; Rai mengajarkan fondasi gerakan dan meninggalkan panduan tiga bentuk Tebasan Senja dalam kantong sarung katana. Nama/diagram ketiga bentuk diwariskan, tetapi Jin belum mampu mewujudkan api sampai tiap debut. Rai sendiri memakai katalog jurusnya, tidak mengaktifkan tiga bentuk Jin di arc ini. Jin berkembang dari ingin melindungi keluarga, menjadi dibutakan dendam, lalu memilih melindungi yang hidup.
- Catatan geografis: desa mempunyai rumah/halaman latihan di sisi sungai yang jauh dari plaza tua di ujung desa. Segel terkubur di bawah plaza; menara muncul dari tanah di titik itu, tidak menelan rumah, halaman latihan, keluarga Jin, atau seluruh jalur evakuasi. Orvak adalah penjaga gerbang lama, bukan anggota KARA yang setia; ia membantu membuka akses dan tetap di bawah agar jalan keluar tidak tertutup. Baro dipercaya Rai mengetahui lokasi persembunyian desa; sesaat sebelum penyerbuan Baro memperdagangkan informasi karena dijanjikan pembebasan tawanan dan keselamatan desa, tetapi Vorgan mengingkari kedua janji. Baro datang mencoba memperingatkan/menolong, terlambat.
- Catatan keutuhan: waktu cerita dari pagi hari pertama sampai fajar berikutnya; epilog E12 berlangsung beberapa jam sesudahnya pada siang hari (jeda pendek di dalam menara, potong waktu jelas). Villain encounter tidak semua kematian; Rakan, Gazan, Vorgan tewas; Brakka/Kairn/Zerath dilucuti dan ditahan; Zerath kemudian memberi bukti, Dargus berbalik membantu. Rai, Mira dan Baro meninggal dengan finalitas; tidak muncul kembali hidup, hanya ingatan singkat bila tertulis. Ren, Torga dan villain sisa tidak debut di arc ini. Nama Lila, Sena, Goro diperkenalkan bersama tetapi masing-masing satu overlay.

### Cold Open & Fixed Opening Placement Lock — WAJIB E01–E12
- Urutan penayangan: **S01 (cold open 30 detik) → OPENING standar 90 detik → S02–S12 (11 × 30 detik)**. Berlaku untuk seluruh 12 episode. S01 sudah menjadi hook naratif, bukan hook tambahan. Tidak membuat scene 0 atau klip cerita baru. Scene 12 E01–E11 tetap TO BE CONTINUED; E12 END OF ARC I.
- S01 diputar sampai durasi selesai, kemudian hard cut/fade singkat yang masuk dalam durasi 90 detik opening. S02 dimulai segera sesudah opening, langsung melanjutkan keadaan terakhir S01 (pose, luka, posisi benda, lokasi/waktu sesuai cut yang tertulis). Referensi start frame S02 adalah frame terakhir **S01 episode terkait**, bukan frame terakhir opening. Jangan memutar ulang S01 sebagai recap, ulang dialog, atau menggunakan audio opening sebagai audio adegan cerita. S01 episode selanjutnya tetap mengikuti keadaan akhir S12 sebelumnya sesuai naskah.
- Timeline final tiap episode: 00:00–00:30 S01; 00:30–02:00 opening; 02:00–07:30 S02–S12. S02 02:00–02:30, S12 07:00–07:30. Total cerita tetap 06:00; total tayang 07:30 di luar credit tambahan. Timings lokal setiap scene (00–30 detik) tidak berubah. Tidak memotong aksi/dialog untuk menyisipkan intro atau title.
- Opening diproduksi satu kali sebagai aset terpisah **OP01-A / OP01-B / OP01-C**, masing-masing standalone 30,000 detik, total 90,000 detik, 16:9, 1280×720, target 24 fps. Reuse file opening yang telah disetujui ketika merakit E01–E12; ini pengulangan intro yang disengaja di tahap editing, bukan izin menyalin soundtrack/dialog scene. Total produksi unik 144 klip cerita + 3 klip opening = 147 klip. Tidak regenerate opening yang sudah LOCKED hanya karena berpindah episode.
- Audio Isolation Lock dan Silent Reference Input Lock tetap berlaku untuk seluruh scene cerita dan produksi tiap klip opening. Opening tidak boleh mengandung dialog, fragmen suara episode, subtitle cerita, atau musik bawaan generator. Render clean plate visual tanpa soundtrack/voice; rencanakan musik original 90 detik sebagai satu track terpisah setelah ketiga klip disetujui, bila pengguna sudah menentukan/meminta lagu. Tidak mengubah musik scene cerita. Logo, title dan transisi akhir ditambahkan di post-production. Durasi final diukur per stream/klip.
- Opening bukan kejadian literal dan bukan sumber perubahan canon; shot-shot simbolik tidak mengubah kondisi senjata/luka/relasi karakter atau debut jurus pada timeline cerita. Tetap desain resmi, proporsi dewasa, mata merah Jin, aura hanya aktif saat fight, dan grafis 2D seperti E01S06 referensi lama. Tidak membuka name card karakter di opening; tetap muncul sekali pada debut cerita. Cameo cast di opening bukan debut naratif, bukan bukti mereka sekutu/musuh; jika penampilan sebelum debut benar-benar ingin dirahasiakan, gunakan siluet/close-up properti saja. Jangan tampilkan nomor lantai lama dari label character sheet: crop karakter tanpa label, Gazan sekarang L6 (bukan L10), Vorgan L7. Tidak memperlihatkan nama/lantai/hasil penjaga, siapa berkhianat, kematian siapa pun, penghancuran desa, asal-usul menara, pertarungan final yang benar-benar terjadi, pecahan katana, atau ketiga efek jurus resmi yang akan dikuasai Jin.

### Konsep opening baru (90 detik) — THE FLOOR: Di Balik Bayangan
Nama konsep kerja, bukan tulisan tambahan di layar. Nuansa dark fantasy, misterius, melankolis, lalu aksi epic. Premis visual: bayangan, cahaya dan perjalanan menuju sesuatu yang belum diketahui. Syal merah dan lentera menjadi motif emosional; silhouette menara sebagai pertanyaan, bukan peristiwa kebangkitan menara. Tidak meniru opening anime tertentu, shot spesifik, musik atau desain logo franchise lain. Gunakan logo THE FLOOR resmi pengguna. Tidak ada tulisan Season 1, episode title, nama jurus, name card atau spoiler.

**Aturan render OP01-A/B/C:** tiga klip standalone dengan gambar acuan, zero video inputs, tanpa extension/previous_video, tanpa retry otomatis. Untuk B/C pakai frame akhir A/B yang disetujui sebagai anchor bila diperlukan (tidak input video/audio), official character composite, graphic reference. Shot berganti sesuai montage; pose dari frame sebelumnya tidak dipaksakan ketika ada match cut ke objek/lokasi berbeda. Semua klip clean plate tanpa teks, suara dialog, musik, atau subtitle bawaan. Soundtrack original baru direncanakan nantinya: opening instrumental/vokal Jepang 90 detik apabila diminta, dengan beat paling kuat saat reveal logo. Tidak menyisipkan lagu sementara. Bukan naskah episode tambahan.

#### OP01-A — 00:00–00:30 | Panggilan yang misterius (klip 1, 30 detik)
| Waktu lokal | Visual dan kamera |
|---|---|
| 00–05 | Mulai gelap dari cold open; debu cahaya dan bara lingkungan melayang, close-up gagang katana biasa yang utuh, kain merah masuk foreground. Bukan adegan desa terbakar. |
| 05–10 | Jin dewasa berdiri membelakangi kamera di jalan pegunungan berkabut; slow push-in, mantel dan syal tertiup angin. Aura OFF. |
| 10–15 | Wide skyline pegunungan dan siluet menara jauh di balik awan. Parallax pepohonan; jangan menunjukkan menara muncul dari tanah atau mekanisme inti. |
| 15–20 | Match cut kain merah ke lentera di rumah, tangan keluarga menyiapkan mangkuk, cahaya hangat. Tidak menunjukkan wajah terluka, jumlah makam, tangisan atau adegan kematian. |
| 20–25 | Siluet Rai berlatih gerakan dasar, Jin menonton/meniru dalam montage simbolik, bukan jurus bernama. Kamera menyapu tiang kayu dan cahaya petang. Aura OFF. |
| 25–30 | Close-up mata merah Jin membuka, tatapan tekad; match cut ke pantulan cahaya di bilah baja normal. Frame akhir bilah/pantulan sebagai jembatan B. |

**Arah musik nanti:** intro lirih, tekstur misterius, motif vokal berkembang; belum ada sound/music yang dibuat.

#### OP01-B — 00:30–01:00 | Wajah-wajah di balik jalan (klip 2, 30 detik)
| Waktu lokal | Visual dan kamera |
|---|---|
| 00–05 | Dari pantulan bilah A ke close-up katana tua dan mata tajam seorang pendekar bermata satu, Baro dalam shot lepas di koridor berkabut. Tidak ada hubungan jelas dengan Jin. |
| 05–10 | Sena berputar tombak di arena latihan kosong, grafis kain biru dan low tracking; tidak mengeluarkan jurus bernama, aura OFF karena latihan ringan. |
| 10–15 | Goro memanggul palu melewati pilar besar, kamera dari rendah ke sudut tiga perempat; Lila mengamati cahaya yang membias pada benda kuno, bukan dokumen rahasia. Shot terpisah, tidak menyatakan mereka sudah menjadi kelompok Jin. |
| 15–20 | Montage close-up siluet anonim berlapis kabut, bentuk cakar, kapak, rantai, perisai, katana ungu terlihat parsial. Jangan nampakkan nama, nomor lantai atau identitas final boss. Bukan duel spesifik yang akan terjadi. |
| 20–25 | Jin di ruang gelap simbolik menghadapi dua sosok anonim; adu senjata nyata, kamera orbit dan whip-pan, aura hitam-abu ON hanya pada fight. Bilah Jin masih baja normal; tidak ada api merah/biru/hitam resmi. |
| 25–30 | Jin menangkis, melakukan tendangan terarah, mendorong salah satu siluet keluar frame; percikan baja menuju lensa, flash putih pekat sebagai match-cut C. Tidak menunjukkan kematian atau pemenang. |

**Arah musik nanti:** build-up ritmis dan transisi menuju reff; aksi harus tetap terbaca, tidak semua slow motion. Musik belum dibuat.

#### OP01-C — 01:00–01:30 | Tekad di balik gelap (klip 3, 30 detik)
| Waktu lokal | Visual dan kamera |
|---|---|
| 00–05 | Flash dari B berubah menjadi percik pertarungan simbolik; Jin menangkis bilah anonim dan melompat menghindar, aura hitam-abu fight-only, kamera tracking rendah. |
| 05–10 | Adu pedang cepat berurutan, close-up kaki, counter dan whip-pan ke wide shot; kedua senjata terlihat utuh dan asli. Tidak ada seruan jurus, skill signature, hasil duel atau identitas Vorgan. |
| 10–15 | Lawan anonim menyapu, Jin blok lalu melepaskan diri. Cut sebelum benturan berikutnya; shot terpisah dari semua cast di ruang mereka masing-masing, bayangan menyatu secara grafis, tidak memperlihatkan hubungan atau takdir mereka. |
| 15–20 | Crane memperlihatkan Jin berjalan ke arah horizon, siluet menara samar dalam awan, mantel berkibar. Fight telah selesai dalam montage: aura OFF; tidak ada luka plot, senjata patah atau api skill. |
| 20–24 | Close-up syal merah, langit gelap, ember lingkungan, Jin mendongak. Kamera pull-back menyisakan ruang komposisi bersih untuk logo. |
| 24–30 | **Reveal logo THE FLOOR resmi** di atas latar gelap/partikel pada puncak musik nanti. Jangan meminta generator membakar teks; overlay logo secara tajam mulai 24 detik (opening global 84 detik). Tahan cukup lama untuk terbaca, fade/hard cut di akhir 30 detik ke S02. |

**Arah musik nanti:** reff/action puncak di bagian B–C, accent paling epic pada reveal logo global 01:24, lalu ending bersih tepat 01:30; timing dirancang untuk lagu original setelah tersedia, bukan klaim sudah disinkronkan. Jangan generate musik/voice atau menempelkan lagu pada saat render visual. Bila track final tersedia, sesuaikan titik cut montage/overlay di dalam opening tanpa menambah durasi; S01/S02 cerita tidak boleh digeser isinya.

**QC anti-spoiler:** periksa tiga klip, total durasi 90,000 detik; identitas, proporsi dan senjata; tidak ada teks selain logo post, tidak ada title Season 1/name card, tidak ada narasi/plot outcome, tidak menampilkan kematian, pengkhianatan, hubungan rahasia, final battle, atau signature api ketiga jurus. Semua shot kontemplatif aura OFF. Fight simbolik tetap adu senjata, aksi cepat, aura Jin hitam-abu; lawan anonim berpakaian netral dengan aura abu netral redup saat aktif, bukan menyerupai penjaga resmi. Hanya benturan/tangkisan dan menghindar, tanpa kontak terbuka yang menciptakan luka, hasil duel, atau luka baru pada timeline canon. Tidak menunjukkan efek jurus resmi. Akhir B/C match-cut bersih. Cek audio opening benar-benar terpisah dari audio scene, tidak ada ucapan scene lama atau SFX bawaan yang mengganggu track final. Opening hanya LOCKED setelah QC pengguna.

### Tiga jurus resmi Jin — Weapon Transformation Lock
| Debut & biaya | Subtitle resmi | Ucapan Jepang tetap | Visual/koreografi |
|---|---|---|---|
| E04S09, teknik pertama; stamina ringan-sedang | Tebasan Senja.. Langkah Pertama : Bulan Purnama | 黄昏の斬撃、第一歩、満月！ | Pedang menyala API MERAH; pivot tubuh, tebasan melingkar tunggal, jalur merah berbentuk lingkaran; SFX api mendesir + metal ring |
| E10S09, setelah mengendalikan duka; biaya tinggi | Tebasan Senja.. Langkah Kedua : Dewa Neraka | 黄昏の斬撃、第二歩、地獄神！ | API BIRU terang pada bilah; kombinasi parry-tebas cepat berurutan, hentakan vertikal akhir; SFX letup biru tajam + bass impact |
| E12S06, sekali di klimaks; nyaris habis stamina | Tebasan Senja.. Langkah Ketiga : Pembelah Dimensi | 黄昏の斬撃、第三歩、次元を裂く刃！ | API HITAM bertepi abu tipis agar terbaca; satu garis tebasan fokus, distorsi/retak ruang sesaat hanya di lintasan bilah, SFX vakum sesaat + retak + dentang. Bukan teleport, bukan membuka portal. Kekuatan ini tidak melampaui radius tebasan terarah dan tidak otomatis merusak inti/panel. |
Api hanya pada bilah/trail selama aktivasi, OFF setelah tebasan. Warna api tidak mengubah aura tubuh Jin. Bentuk, panjang, gagang, fisik katana tidak berubah, tidak auto-repair. Tidak ada Matahari Pagi/Matahari Terbenam, langkah 4/5 atau jurus tambahan. Skill dasar fisik tetap boleh tanpa nama. Seruan lengkap sekali pada aktivasi yang ditulis, tidak teriak berulang. Luka nyata dan biaya stamina tetap berlaku. Ucapan Jepang di atas dipilih sebagai padanan tetap untuk produksi, bukan nama tambahan.
 
### Battle skill non-Jin (2 biasa + 1 andalan; katalog lama dipertahankan, penempatan sesuai cerita baru)
Nama Indonesia di bawah adalah subtitle. Ucapan Jepang tetap sebagaimana ditulis di scene. Tidak wajib memakai tiga sekaligus; gerakan biasa tanpa nama bebas di luar teknik spesial. Setiap seruan di naskah berarti skill benar-benar digunakan pada beat tersebut. Tidak ada seruan tanpa aksi, tidak ada duplikasi.
| Tokoh | Biasa 1 — JP | Biasa 2 — JP | Andalan — JP |
|---|---|---|---|
| Rai | Pedang Warisan: Jejak Baja — 継承剣・鋼の軌跡 | Tangkis Sang Surya — 陽の受け流し | Sumpah Pelindung — 守護の誓い |
| Baro | Mata Tunggal: Balik Arus — 隻眼・逆流 | Jejak Sunyi — 無音の足跡 | Hening Bermata Satu — 隻眼の静寂 |
| Sena | Tombak Kilat — 雷の槍 | Sapu Angin Biru — 蒼風薙ぎ | Taring Langit Beruntun — 天牙連突 |
| Goro | Palu Bara — 炎の槌 | Benteng Besi Membara — 焔鉄の盾 | Getar Gunung — 山鳴り |
| Lila | Jarum Embun — 露の針 | Kepak Angin — 風の羽ばたき | Tarian Hujan Kristal — 水晶雨の舞 |
| Zarek | Disiplin KARA: Baris Baja — カラの鉄陣 | Sayat Legion — 軍勢の斬り | Hukum Sang Prajurit — 兵士の掟 |
| Rakan | Cakar Buas — 野獣の爪 | Lompatan Pemangsa — 捕食者の跳躍 | Amukan Taring Besi — 鉄牙の猛襲 |
| Brakka | Kapak Meremuk — 粉砕斧 | Sapu Raksasa — 巨人の薙ぎ | Gemuruh Penghancur — 破壊の轟き |
| Kairn | Rantai Menjalar — 這い鎖 | Jeratan Baja — 鋼の拘束 | Lingkaran Sang Penawan — 囚人の輪 |
| Zerath | Duet Bayangan — 影の二重奏 | Pantulan Palsu — 偽りの反射 | Takhta Kembar — 双影の玉座 |
| Dargus | Tameng Benteng — 城塞の盾 | Dorong Benteng — 城壁押し | Benteng Tak Tergoyah — 不動の城塞 |
| Gazan | Pedang Raksasa: Belah Batu — 大剣・岩割り | Guntur Baja — 鋼の雷 | Hancurnya Benteng — 城塞崩し |
| Vorgan | Titah Kegelapan — 闇の勅命 | Rantai Bayang Takhta — 王座の影鎖 | Putusan Sang Penguasa — 覇者の裁き |

Skill/palet mengikuti senjata khas: Rai oker terkontrol; Baro parry dan counter perak; Sena tusuk/ayun tombak biru; Goro blok/hantam palu jingga; Lila tusuk tombak pendek sian; Rakan cakar hijau; Brakka kapak tembaga; Kairn rantai teal tetap terhubung ke borgol; Zerath bayangan ilusi indigo, hanya satu tubuh asli; Dargus perisai kuningan, tanpa senjata baru; Gazan greatsword merah-gunmetal; Vorgan katana ungu gelap (bayang VFX, tidak menghasilkan rantai fisik). Mira dan Orvak tidak berduel. Zarek bertarung sesuai naskah dan keluar dari arc sebagai pasukan ditahan, tidak mengambil peran final boss. Ren tidak muncul.

### Ledger kontinuitas utama (semua tanda bertahan; tidak reset saat scene/episode berganti)
- E01: Jin katana kayu untuk latihan; mantel utuh, tanpa luka. Rai katana baja asli, Mira non-petarung.
- E02S05: sayat pipi kanan anatomis Jin (bukan kanan layar), darah/debu dan lecet kecil; luka tetap sampai akhir, kemudian kering. E02S06: katana kayu patah, ditinggal. E02S09: menerima katana asli Rai utuh. Syal merah tetap, pakaian berdebu.
- E03S08: cakar melukai bahu kiri anatomis, mantel bahu kiri robek. E03S11: bilah katana Rai patah, pungut gagang + pecahan. E04S02: bahu kiri dibalut di bawah/atas robekan tanpa memperbaiki mantel. E04S07: katana cadangan gudang diambil, katana Rai patah disimpan terbungkus; gunakan cadangan sampai E09. E05S06: luka lengan bawah kiri, dibalut E06S04; tidak pindah sisi. E07S06: luka kecil paha kanan; E08S02: balutan dan istirahat pendek.
- E09S05: benturan pada rusuk kanan Jin; tetap nyeri, tidak reset. E09S08: katana cadangan rusak dan ditinggal, E09S11: Jin mengambil katana lama Baro yang masih utuh (identitas terpisah; tidak menyatukan dengan bilah Rai). E11S06: luka baru pada sisi kiri pinggang/mantel; tidak fatal, darah dan stamina turun. E12: semua luka, robekan serta debu tetap ada; setelah perawatan boleh perban bersih di lokasi yang sama, bekas luka tidak hilang. Jin tidak tiba-tiba sembuh setelah jurus.
- Baro: penutup mata hitam satu sisi sesuai sheet, katana tua; E04S05 bahu kanan terluka ringan, dibalut E04S11; E05S06 lengan kanan memar/lecet, dibalut sebelum masuk E06S07; E09 pengorbanan luka fatal, meninggal. Sena: luka lengan kanan E06S08, dibalut; Goro: luka bahu kiri E08S06, dibalut; Lila: lecet telapak tangan E06S07, dibalut. Dargus: luka ringan pergelangan E08S07. Lawan yang terluka carry luka di scene berikutnya, tidak reset. Pakaian tetap desain resmi, rusak sesuai ledger. Rai dan Mira meninggal E02, jenazah dihormati di E12; tidak dimunculkan hidup kecuali ingatan tertulis.

---

# EPISODE 01 — Janji yang Tak Terpenuhi
Emosi: ancaman tersembunyi, kehangatan rumah, tekad kecil, ketakutan. Musik original minimal (pagi hangat, motif ketukan tiga kali, nada disonan saat bahaya). Semua aura OFF; latihan fisik biasa, tidak ada jurus api.

### E01S01 — Tanda di pohon
- 00–10s | Pagi berkabut. Rai berhenti di jalan hutan ketika melihat lambang KARA baru terukir pada batang pohon. Kamera dari belakang menuju close-up mata Rai. [Name card RAI | AYAH JIN.]
- 10–20s | Rai menelusuri guratan, wajah berubah tegang. Ia mengusap serbuk kayu, melihat jejak kaki menuju desa. Rai (lirih) 「まさか……ここまで来たのか。」 / “Tidak mungkin... mereka sampai ke sini.”
- 20–30s | Rai mengikis lambang, menutup bekas dengan tanah, mendengar lonceng pagi. Dari kejauhan, suara Jin memanggilnya. Jin (offscreen, ceria) 「父さん！ 見ててくれ！」 / “Ayah! Lihat ini!” Rai menyembunyikan kegelisahan dan berjalan pulang; cut ke halaman.

### E01S02 — Ayunan yang salah
- 00–10s | Jin dewasa muda mengayun pedang kayu di halaman, kaki tergelincir ringan. [Name card JIN | PENDEKAR KATANA.] Rai masuk dan menahan tawa. Jin (kesal) 「またかよ……。」 / “Gagal lagi...”
- 10–20s | Rai menunjuk kaki Jin, tidak menyentuh bilah. Rai (santai) 「肩に力が入りすぎだ。」 / “Bahumu terlalu tegang.” Jin (cemberut) 「力を抜いたら、弱くなるだろ。」 / “Kalau kulemaskan, nanti malah lemah.”
- 20–30s | Rai memperagakan gerakan kecil seimbang, Jin mencoba dan tetap meleset. Rai (tersenyum) 「黄昏の斬撃も、足が基本だ。」 / “Tebasan Senja juga dimulai dari pijakan yang benar.” Jin mengatur napas, kaki siap.

### E01S03 — Latihan terakhir pagi ini
- 00–10s | Jin kembali mencoba. Pedang kayu menyentuh tiang dengan bunyi tumpul, bukan duel. Jin (frustrasi) 「何年やっても、父さんに追いつけない。」 / “Sudah bertahun-tahun, aku masih belum bisa menyamai Ayah.”
- 10–20s | Rai duduk di tangga dan menepuk tempat sebelah. Rai (hangat) 「俺も昔は下手だった。」 / “Dulu Ayah juga payah.” Jin (tidak percaya) 「嘘だろ。」 / “Masa sih?”
- 20–30s | Rai menunjuk tiang yang penuh bekas lama, tertawa kecil. Rai 「あれ、半分は俺だ。」 / “Separuh bekas itu ulah Ayah.” Jin tertawa, menerima botol air. Mira memanggil dari rumah; keduanya berbalik ke pintu.

### E01S04 — Jahitan ibu
- 00–10s | Di rumah, Mira memperbaiki ujung syal merah Jin yang lepas benang. [Name card MIRA | IBU JIN.] Mira (mengernyit sayang) 「またほつれてる。」 / “Lepas lagi jahitannya.”
- 10–20s | Jin duduk diam, mengulurkan kain. Jin (malu) 「ごめん。木に引っかけた。」 / “Maaf. Tersangkut pohon.” Mira (menggoda) 「木まで相手にするの？」 / “Pohon juga kamu ajak bertarung?”
- 20–30s | Jin tersenyum malu, Mira melingkarkan syal kembali. Mira 「大事にしなさい。」 / “Jaga baik-baik, ya.” Jin 「うん。」 / “Iya, Bu.” Rai berdiri di ambang pintu memperhatikan mereka.

### E01S05 — Meja keluarga
- 00–10s | Makan siang, tiga mangkuk. Rai mencuri sepotong makanan dari piring Jin. Jin (protes) 「あっ、俺のだ！」 / “Ah, itu punyaku!” Rai (pura-pura serius) 「剣士は油断するな。」 / “Pendekar tidak boleh lengah.”
- 10–20s | Mira menyikut lembut Rai. Mira (tertawa) 「子供みたいね、二人とも。」 / “Kalian berdua seperti anak-anak.” Jin (tertawa) 「父さんのせいだよ。」 / “Itu gara-gara Ayah.”
- 20–30s | Rai tiba-tiba menatap suara burung di luar; tangan menegang. Jin 「夕飯までに、あの技を見せるよ。」 / “Nanti sebelum makan malam, kutunjukkan gerakan itu.” Mira menaruh mangkuk, bangga. Rai mengangguk agak terlambat.

### E01S06 — Janji kecil
- 00–10s | Mira mengemas sisa makanan untuk warga. Jin membantu. Mira (hangat) 「無理はしないでね。」 / “Jangan memaksakan diri, ya.” Jin 「わかってるよ。」 / “Aku tahu.”
- 10–20s | Rai menyandarkan pedang kayu ke dinding. Rai (berat, menyembunyikan takut) 「今夜は三人で食べよう。」 / “Malam ini kita makan bertiga.” Jin (cerah) 「約束だぞ。」 / “Janji, ya.”
- 20–30s | Mereka menautkan jari kelingking sebentar. Mira tersenyum, Rai memalingkan mata ketika langkah di luar terdengar. Jin membawa keranjang keluar; pintu tertutup.

### E01S07 — Harga diri kecil
- 00–10s | Jalan desa. Seorang warga tua kesulitan menaikkan karung ke rak; Jin membantu, hampir jatuh tetapi memegangnya. Warga (lega) 「助かったよ、ジン。」 / “Kau menolongku, Jin.”
- 10–20s | Seorang anak mengejar bola menuju gerobak; Jin menahan gerobak dan mengembalikan bola. Anak (gembira) 「ありがとう！」 / “Terima kasih!” Jin (senyum natural) 「次は気をつけろよ。」 / “Lain kali hati-hati.”
- 20–30s | Jin melihat bayangan dua orang bersenjata jauh di jalan, lalu keduanya hilang di balik bukit. Suara desa mendadak terasa tipis. Jin (ragu) 「……旅人か？」 / “...Pengembara?” Ia berbalik ke rumah.

### E01S08 — Laci terlarang
- 00–10s | Cut ke Rai membuka laci tersembunyi. Katana asli terlihat utuh, secarik peta dengan lambang segel, dan surat lama. Ia memasukkan surat ke kantong mantel dan menyelipkan panduan tiga bentuk Tebasan Senja ke kantong kecil pada sarung katana.
- 10–20s | Mira masuk, melihat bilah. Mira (suara rendah) 「見つかったの？」 / “Mereka menemukan kita?” Rai (menahan takut) 「まだ、わからない。」 / “Aku belum tahu.”
- 20–30s | Mira menatap keluar, tidak histeris. Mira 「ジンには？」 / “Bagaimana dengan Jin?” Rai 「今は言えない。」 / “Belum bisa kukatakan.” Rai menutup laci dan membawa katana; Mira mengambil keranjang evakuasi.

### E01S09 — Burung yang pulang
- 00–10s | Jin kembali, melihat ayah membawa katana asli. Jin (penasaran) 「父さん、その刀……使うのか？」 / “Ayah, katana itu... mau dipakai?”
- 10–20s | Rai menatapnya, menepuk kepala/bahu, bukan merendahkan. Rai 「今日は母さんのそばにいてくれ。」 / “Hari ini, temani Ibumu.” Jin (bingung) 「何かあったの？」 / “Ada apa?”
- 20–30s | Rai tidak menjawab, angin menjatuhkan keranjang. Burung kabur serentak, cahaya mulai meredup menjelang petang. Mira menarik Jin dekat pintu; lonceng bahaya berbunyi sekali.

### E01S10 — Lonceng dari gerbang
- 00–10s | Lonjakan panik warga, lonceng bertubi. Low tracking kaki berlari, asap jauh. Warga (panik) 「門に兵士がいる！」 / “Ada pasukan di gerbang!”
- 10–20s | Jin membawa pedang kayu, Rai menghalanginya. Jin 「俺も行く！」 / “Aku ikut!” Rai (tegas) 「母さんと逃げ道を確かめろ。」 / “Periksa jalur keluar bersama Ibumu.”
- 20–30s | Mira menggenggam lengan Jin. Mira 「こっちよ、ジン。」 / “Lewat sini, Jin.” Jin menoleh sekali; Rai berjalan ke gerbang, memegang katana bersarung.

### E01S11 — Tamu tak diundang
- 00–10s | Gerbang depan, Zarek dan pasukan KARA berbaris, tidak ada serangan dulu. [Name card ZAREK | PRAJURIT KARA.] Zarek (dingin) 「抵抗するな。道を開けろ。」 / “Jangan melawan. Buka jalan.”
- 10–20s | Rai berdiri di depan warga. Rai (tenang) 「ここに何の用だ。」 / “Apa urusan kalian di sini?” Zarek menggeser langkah, memberi jalan kepada sosok ungu.
- 20–30s | Vorgan turun dari bayang gerbang, katana hitam-ungu dalam sarung, mata ungu. [Name card VORGAN | PEMIMPIN KARA.] Vorgan (tenang) 「久しぶりだな、ライ。」 / “Sudah lama, Rai.” Rai membeku; tidak ada aura.

### E01S12 — Kau mengenalnya?
- 00–10s | Jin dan Mira menuju jalan samping, mendengar percakapan. Rai (tertahan) 「なぜ、ここがわかった。」 / “Bagaimana kau menemukan tempat ini?”
- 10–20s | Vorgan menatap pedang Rai, bukan warga. Vorgan (rendah) 「私たちが築いたものを、葬れると思ったか。」 / “Kau pikir apa yang kita bangun bisa dikubur begitu saja?” Rai mengeratkan genggaman.
- 20–30s | Jin berhenti di tepi jalan, Mira menariknya menjauh. Jin (terkejut) 「父さん……あいつを知ってるのか？」 / “Ayah... kau mengenalnya?” Rai melirik Jin tanpa jawaban. Hard cut ke gelap; overlay TO BE CONTINUED pada 27–30s.

# EPISODE 02 — Malam Terakhir
Emosi: ketegangan, pilihan salah, kehilangan, keputusan melindungi. Musik original perkusi tegang, lalu hening saat duka, motif keluarga piano jarang. Cahaya api lingkungan bukan aura.

### E02S01 — Tuntutan Vorgan
- 00–10s | Lanjut dari Rai dan Vorgan di gerbang, Jin/Mira pada sisi jalan. Vorgan (dingin) 「最後の封印はどこだ。」 / “Di mana segel terakhir?”
- 10–20s | Rai (tegas, rahang menegang) 「もう終わった話だ。」 / “Urusan itu sudah berakhir.” Vorgan 「私には終わっていない。」 / “Bagiku belum.”
- 20–30s | Vorgan memberi isyarat tangan. Pasukan menyingkirkan warga dan menggeledah; Rai menghunus katana. Mira menarik Jin ke lorong. SFX logam, aura Rai/Vorgan ON hanya saat senjata mulai berhadapan di akhir.

### E02S02 — Dua pedang lama
- 00–10s | Rai menangkis pertama, lindungi pintu pengungsian. Rai (seruan) 「継承剣・鋼の軌跡！」 / “Pedang Warisan: Jejak Baja!” Tebas diagonal oker, Vorgan menahan.
- 10–20s | Vorgan memutar katana dalam counter ungu. Vorgan (tajam) 「闇の勅命！」 / “Titah Kegelapan!” Rai terdorong dan mengalami sayat lengan kanan, darah stylized.
- 20–30s | Rai 「守護の誓い！」 / “Sumpah Pelindung!” Rangkaian tebasan protektif oker menahan Vorgan, mengalihkan duel menjauh dari rumah. Rai (berteriak) 「今だ、逃げろ！」 / “Sekarang, lari!” Cut Jin dan Mira berlari.

### E02S03 — Jalan keluar
- 00–10s | Mira menuntun Jin serta warga ke jembatan kayu; asap di jalan. Mira (fokus) 「川沿いに！ こっち！」 / “Lewat sungai! Ke sini!”
- 10–20s | Jin membantu warga tua turun tangga, mendengar dentang pedang Rai. Jin (cemas) 「母さん、父さんが……。」 / “Bu, Ayah...”
- 20–30s | Mira merangkul bahunya dan menunjuk keluarga pengungsi. Mira (tegas) 「今はこの人たちを守って。」 / “Sekarang lindungi mereka.” Jin mengangguk, namun memandang kembali ke arah gerbang.

### E02S04 — Keputusan yang keliru
- 00–10s | Seorang warga memegang pintu jalur sungai, Jin melihat siluet Rai tersudut di ujung jalan. Jin (spontan) 「父さん！」 / “Ayah!”
- 10–20s | Mira menahan Jin. Mira 「待ちなさい、ジン！」 / “Tunggu, Jin!” Jin 「すぐ戻る！」 / “Aku segera kembali!” Jin berlari dengan pedang kayu.
- 20–30s | Mira tidak mengejar, memilih membantu warga yang terjatuh. Mira (mendorong warga) 「先に行って！ 振り向かないで！」 / “Jalan dulu! Jangan menoleh!” Jin memasuki jalan penuh asap, Zarek menghalangi.

### E02S05 — Kayu melawan baja
- 00–10s | Zarek menarik katana besi. Jin menyerbu dengan pedang kayu; tubuh Jin aura visual hitam-abu tipis, tanpa api. Zarek (mengejek) 「木の剣で、何をする気だ。」 / “Mau apa dengan pedang kayu itu?”
- 10–20s | Zarek 「軍勢の斬り！」 / “Sayat Legion!” Tangkis kayu, counter menyayat pipi kanan anatomis Jin; darah menetes, Jin tersentak. Jin (menahan sakit) 「くっ……！」 / “Kh...!”
- 20–30s | Jin mencoba tendangan dan ayunan, Zarek memukul sisi pedang kayu. Jin jatuh di jalan, mantel kena debu. Zarek mengangkat pedang, Rai muncul dari samping.

### E02S06 — Ayah masih berdiri
- 00–10s | Rai 「陽の受け流し！」 / “Tangkis Sang Surya!” menahan Zarek, counter mendorongnya. Kayu Jin terbelah oleh sisa benturan; dua bagian tertinggal.
- 10–20s | Vorgan masuk dari belakang; Rai menerima luka di sisi tubuh saat menahan serangan berikutnya, tetap berdiri. Zarek mundur atas isyarat Vorgan untuk mencari segel. Rai (berteriak) 「ジン、母さんの所へ！」 / “Jin, kembali ke Ibumu!”
- 20–30s | Jin mencoba bangun, Rai (marah karena takut) 「行け！」 / “Pergi!” Jin berlari tanpa pedang, darah pipi kanan. Zarek memberi isyarat telah menemukan segel. Vorgan memilih mengejar tujuan itu dan meninggalkan Rai yang terluka. Rai tertatih menuju jalur sungai ketika duel berakhir; aura OFF.

### E02S07 — Terlambat
- 00–10s | Jin kembali ke jalur sungai. Serangan pada bangunan fiksi membuat atap runtuh, asap dan debu. Ia memanggil, berlari. Jin (panik) 「母さん！」 / “Ibu!”
- 10–20s | Mira tergeletak di tepi jalur setelah melindungi warga yang keluar dari bangunan runtuh; warga lain telah melewati pintu. Luka fatal tidak ditampilkan grafis. Jin berlutut, memegang tangan Mira. Jin 「母さん、起きて。帰ろう。」 / “Ibu, bangun. Ayo pulang.”
- 20–30s | Mira membuka mata sesaat, menyentuh syal Jin. Mira (sangat lemah) 「……生きて、ジン。」 / “...Hiduplah, Jin.” Tangannya lemas. Jin (suara pecah) 「いやだ……。」 / “Aku tidak mau...” Hening, hanya api jauh.

### E02S08 — Yang tidak bisa dilindungi
- 00–10s | Jin memeluk Mira, menangis tanpa teriak panjang. Suara langkah dan batuk Rai dari balik asap. Jin menoleh.
- 10–20s | Rai duduk bersandar, luka fatal, katana masih utuh. Jin berlari dan menopangnya. Jin (putus asa) 「父さん！ 母さんが、母さんが……。」 / “Ayah! Ibu... Ibu...” Rai melihat tubuh Mira dari tempatnya, wajah runtuh. Rai (serak) 「わかっている。」 / “Ayah tahu.”
- 20–30s | Jin menunduk dekat Rai, pipinya berdarah. Jin 「俺が弱いから……。」 / “Karena aku lemah...” Rai mengangkat tangan perlahan, menahannya bicara. Musik sangat minim.

### E02S09 — Katana dan janji
- 00–10s | Rai menggenggam tangan Jin dan menggulirkan katana utuh ke pangkuannya. Rai (lemah, jernih) 「自分を責め続けるな。」 / “Jangan terus menyalahkan dirimu.”
- 10–20s | Jin (menangis tertahan) 「夕飯……まだ一緒に食べてない。」 / “Makan malam... kita belum makan bersama.” Rai menatapnya dengan lembut.
- 20–30s | Rai 「ごめんな、ジン。」 / “Maaf, Jin.” Tangannya jatuh. Jin memegang erat tangan ayahnya; napas Rai berhenti. Tidak ada aura. Hening beberapa detik sebelum cut.

### E02S10 — Segel runtuh
- 00–10s | Cut ke ruang batu di bawah plaza tua ujung desa, jauh dari rumah dan jalur sungai: Vorgan dan Zarek berada di depan segel berbentuk cincin. Vorgan mengamati ukiran yang rusak. Zarek 「準備できました。」 / “Semuanya siap.”
- 10–20s | Vorgan 「始めろ。」 / “Mulai.” Batu segel pecah melalui mekanisme fantasi, gelombang cahaya lingkungan, tanah retak; bukan jurus atau aura karakter.
- 20–30s | Cut Jin di jalan, masih dekat jenazah keluarga, katana Rai di genggaman. Getaran mengguncang reruntuhan. Kamera crane naik ketika debu memenuhi langit; menara gelap muncul sangat tinggi dari plaza di kejauhan; rumah/halaman latihan dan jenazah berada di sisi sungai di luar tapaknya.

### E02S11 — Menara Iblis
- 00–10s | Wide skala menara raksasa, batu dan debu menjalar; gerbang membuka jauh di depan. Jin berdiri perlahan, masih terluka.
- 10–20s | Jin melihat rombongan warga diikat dibawa pasukan KARA melalui gerbang. Seorang tawanan dewasa dari E01S07 melihatnya. Tawanan (teriak) 「ジン！ 助けてくれ！」 / “Jin! Tolong kami!”
- 20–30s | Jin menatap keluarga, lalu para tawanan. Ia menutupi jenazah dengan kain dari rumah yang runtuh, menggenggam katana utuh. Tidak berbicara. Angin membawa debu ke arah menara.

### E02S12 — Masih ada yang hidup
- 00–10s | Jin berlutut sekali di depan kain yang menutup keluarga, tangan gemetar. Jin (lirih) 「……行ってくる。」 / “...Aku berangkat.”
- 10–20s | Ia berdiri, memandang gerbang. Jin (suara rendah, tekad bercampur duka) 「まだ、助けられる人がいる。」 / “Masih ada orang yang bisa kuselamatkan.”
- 20–30s | Tracking dari belakang, Jin berjalan ke gerbang; syal merah utuh, pipi kanan berdarah, katana Rai utuh. Siluet Orvak menunggu di depan. Jin berhenti beberapa langkah darinya. Overlay TO BE CONTINUED 27–30s.

# EPISODE 03 — Gerbang Kematian
Emosi: waspada, teror fisik, kemenangan pahit. Musik original drone batu, perkusi cepat pada combat. Jin belum punya jurus bernama; aura hanya VFX.

### E03S01 — Penjaga gerbang
- 00–10s | Dari posisi akhir, Orvak bersandar pada tongkat. [Name card ORVAK | PENJAGA GERBANG.] Jin menahan napas. Orvak (datar) 「まだ帰れるぞ。」 / “Kau masih bisa pulang.”
- 10–20s | Jin (dingin) 「人が連れて行かれた。」 / “Orang-orang dibawa masuk.” Orvak 「私は出口を守っている。」 / “Aku menjaga jalan keluar mereka.”
- 20–30s | Jin menatap pintu. Jin 「あいつらを返してもらう。」 / “Aku akan membawa mereka kembali.” Orvak memutar kepala, melihat katana Rai, mengangkat tongkat untuk membuka jalan.

### E03S02 — Sebelum matahari terbit
- 00–10s | Gerbang mulai bergerak; Orvak menunjukkan tujuh ukiran vertikal di dinding. Orvak (serius) 「七階まである。ヴォルガンは最上階だ。」 / “Ada tujuh lantai. Vorgan di lantai paling atas.”
- 10–20s | Orvak menunjuk ukiran matahari di atas. Orvak 「夜明けまでに、核が目覚める。」 / “Saat fajar, inti menara akan aktif.” Jin 「捕まった人たちは？」 / “Bagaimana para tawanan?”
- 20–30s | Orvak (berat) 「間に合わなければ、死ぬ。」 / “Jika terlambat, mereka mati.” Jin mengepalkan tangan, berjalan melewati pintu. Orvak tetap membuka jalur pulang; ia tidak berduel.

### E03S03 — Jejak di lantai batu
- 00–10s | Lorong L1. Jin melewati goresan cakar di batu, noda darah tua dan bekas rantai, cahaya api normal. Napas menggema.
- 10–20s | Suara jeruji; Jin melihat tawanan dari desa di sel kecil. Tawanan (lemah) 「ジン……来るな。」 / “Jin... jangan datang.” Jin 「今、出してやる。」 / “Aku akan mengeluarkanmu.”
- 20–30s | Jin mencoba memeriksa grendel sel yang terkunci; kunci sebenarnya dibawa Rakan. Bunyi cakar menyeret batu. Ia menarik tangan, memutar tubuh dan menghunus katana Rai utuh.

### E03S04 — Rakan
- 00–10s | Rakan keluar dari kolom reruntuhan, sepasang cakar tetap pada tangan. [Name card RAKAN | PENJAGA LANTAI 1.] Rakan (menyeringai) 「鼠が一匹、迷い込んだか。」 / “Seekor tikus tersesat rupanya.”
- 10–20s | Jin (menahan gugup) 「その人を返せ。」 / “Lepaskan dia.” Rakan 「欲しけりゃ、奪ってみろ。」 / “Kalau mau, coba rebut.”
- 20–30s | Rakan merendahkan tubuh dan menerjang; aura hijau-teal dan Jin hitam-abu ON. Kamera rendah menyusur lantai, cakar bertemu katana, percik pertama. Tidak ada luka baru dari blok itu.

### E03S05 — Cakar Buas
- 00–10s | Rakan 「野獣の爪！」 / “Cakar Buas!” Sapuan cepat dua sisi, Jin menangkis kiri-kanan dengan bilah utuh, kamera orbit.
- 10–20s | Jin mundur di antara pilar, counter dan tendang kaki Rakan; lawan mendarat gesit. Rakan (tertawa) 「遅い！」 / “Lambat!”
- 20–30s | Rakan mengejar; Jin bertahan, tumit menyentuh dinding. Jin (terengah) 「見えない……！」 / “Aku tidak bisa membacanya...!” Cakar menahan ujung katana; transisi duel tanpa reset.

### E03S06 — Lompatan Pemangsa
- 00–10s | Rakan mundur lalu 「捕食者の跳躍！」 / “Lompatan Pemangsa!” Melompat diagonal dari pilar dengan afterimage teal, Jin berguling.
- 10–20s | Jin menangkis dan membalas gores dangkal di lengan kanan Rakan; darah tipis, Rakan mendesis. Jin tidak merayakan. Cakar kiri menyapu di bawah katana.
- 20–30s | Rakan mengubah arah ke sel tawanan. Rakan (kejam) 「お前より、そいつの方が楽だ。」 / “Yang itu lebih gampang daripada kau.” Jin mengejar, menempatkan tubuh di depan jeruji.

### E03S07 — Tidak lagi sendirian
- 00–10s | Jin menahan cakar di dekat sel dengan katana, tawanan merunduk. Rakan menekan.
- 10–20s | Tawanan (takut) 「逃げろ！ お前まで死ぬ！」 / “Lari! Kau juga akan mati!” Jin (keras) 「嫌だ！」 / “Tidak mau!”
- 20–30s | Jin memutar bilah dan menarik Rakan menjauh dari sel; tendangan mendorong posisi lawan. Rakan berputar balik cepat, siap serangan andalan. Aura aktif.

### E03S08 — Amukan Taring Besi
- 00–10s | Rakan 「鉄牙の猛襲！」 / “Amukan Taring Besi!” Cakar bersilang, Jin menahan dua benturan, yang terakhir menyayat bahu kiri anatomis.
- 10–20s | Mantel kiri robek, darah terlihat; Jin jatuh satu lutut, katana tetap utuh. Rakan (mengejek) 「立てるか？」 / “Masih bisa berdiri?”
- 20–30s | Jin menggigit sakit, mencoba angkat katana, echo pendek nonverbal latihan kaki Rai (cut 1–2 detik, tidak ulang audio). Jin menatap posisi kaki sendiri dan berdiri lagi, bahu kiri tetap lemah.

### E03S09 — Satu gerakan
- 00–10s | Rakan menerjang, Jin memiringkan tubuh dan menggeser poros seperti Rai. Bilah menangkis dengan sudut kecil, bukan spam ayun.
- 10–20s | Jin (napas tenang) 「力じゃない……。」 / “Bukan soal tenaga...” Ia melangkah ke sisi, mendorong Rakan menjauh dari sel.
- 20–30s | Rakan menyerang lagi, Jin bersiap dengan tatapan fokus; kamera close kaki stabil, lalu wide kedua siluet. Tidak ada api jurus.

### E03S10 — Menang untuk orang hidup
- 00–10s | Duel real-time: cakar silang, parry, Jin menjatuhkan siku lawan melalui tangkisan dan melangkah ke celah.
- 10–20s | Jin menyelesaikan tebasan biasa ke siluet kepala Rakan dalam impact frame, tanpa close-up gore. Rakan roboh, aura OFF; luka sebelumnya tetap hingga jatuh.
- 20–30s | Jin terhuyung, menarik napas; aura OFF, katana retak tipis dari benturan. Ia melihat tawanan. Jin (lelah) 「もう大丈夫だ。」 / “Sekarang sudah aman.” Berjalan ke gerigi kunci.

### E03S11 — Bilah peninggalan
- 00–10s | Jin mengambil kunci dari Rakan, membuka sel. Tawanan (lega) 「ありがとう……。」 / “Terima kasih...” Jin tersenyum tipis.
- 10–20s | Saat mengangkat katana yang retak, bilah patah, bagian ujung jatuh keras. Jin (terkejut) 「……父さんの刀が。」 / “...Pedang Ayah.”
- 20–30s | Jin memungut pecahan, membungkus dengan kain seadanya dan menemukan panduan lipat di kantong sarung. Gagang sisa tetap patah. Panduan disimpan bersama pecahan. Tawanan menolong Jin membuka panel pengunci akses L1 dengan kunci Rakan, lalu berjalan kembali ke gerbang yang dijaga Orvak. Akses tangga L2 kini terbuka. Jin berlutut melihat pecahan, suara langkah mendekat.

### E03S12 — Satu mata
- 00–10s | Baro muncul dari balik kolom, katana tua masih tersarung, penutup mata hitam sesuai sheet. [Name card BARO | PENDEKAR BERMATA SATU.] Baro (kaget lirih) 「その刀……。」 / “Pedang itu...”
- 10–20s | Jin menoleh, mengangkat gagang patah sebagai ancaman. Jin (curiga) 「誰だ、お前。」 / “Siapa kau?” Baro 「ライの刀だな。どこで手に入れた。」 / “Itu pedang Rai. Dari mana kau mendapatkannya?”
- 20–30s | Jin mengeraskan rahang dan berdiri meski bahu sakit. Jin 「なぜ父さんを知ってる？」 / “Kenapa kau mengenal Ayah?” Baro membeku sesaat. Aura OFF, tidak duel. Overlay TO BE CONTINUED 27–30s.

# EPISODE 04 — Alasan untuk Bertahan
Arena L2: bengkel/forge dengan tungku, jembatan besi, roda gigi dekoratif. Musik original perkusi logam dan motif Baro gesek rendah. Jin memakai fragmen Rai sampai mendapat katana cadangan; tidak ada perubahan bentuk magis.

### E04S01 — Nama yang dikenalnya
- 00–10s | Jin berdiri dengan gagang patah, Baro muncul dari koridor servis L1 setelah memeriksa sel lain; ia menunjukkan telapak kosong. Jalur servis ini bukan pintasan ke lantai atas. Baro (datar) 「昔の知り合いだ。」 / “Kenalan lama.” Jin (curiga) 「それだけか？」 / “Cuma itu?”
- 10–20s | Baro menatap darah di bahu kiri Jin. Baro 「まず傷を見せろ。」 / “Perlihatkan lukamu dulu.” Jin mundur. Jin 「近づくな。」 / “Jangan mendekat.”
- 20–30s | Baro meletakkan kain perban di lantai, mundur dua langkah, menunggu. Baro 「死んだら、聞きたいことも聞けないぞ。」 / “Kalau mati, kau tak bisa menanyakan apa pun.” Jin menatap perban; aura OFF.

### E04S02 — Perban
- 00–10s | Jin sendiri memasang perban bahu kiri pada mantel robek, Baro menunjuk cara membalut tanpa mengubah sisi. Baro (cepat) 「強く締めすぎるな。」 / “Jangan ikat terlalu kencang.”
- 10–20s | Jin (dingin) 「名前は？」 / “Namamu?” Baro 「バロだ。」 / “Baro.” Jin menahan sakit ketika mengencangkan ikatan.
- 20–30s | Baro menawarkan berjalan bersama; Jin memasukkan pecahan Rai yang dibungkus ke ikat pinggang. Baro 「上へ行くなら、一緒に来い。」 / “Kalau mau naik, ikut denganku.” Jin 「信用したわけじゃない。」 / “Bukan berarti aku mempercayaimu.” Mereka menuju tangga.

### E04S03 — Tungku yang hidup
- 00–10s | Tangga ke L2, kamera crane reveal bengkel besar; gigi mesin, bara, gudang pedang di kiri dan panel kontrol pintu di kanan. Jangan ada aura.
- 10–20s | Baro menunjuk pintu. Baro 「各階の錠を外さないと進めない。」 / “Kunci tiap lantai harus dibuka agar bisa naik.” Jin melihat panel.
- 20–30s | Jin mendengar dentuman kapak, berhenti. Brakka muncul membawa kapak besar. [Name card BRAKKA | PENJAGA LANTAI 2.] Brakka (meremehkan) 「見覚えのある顔だな、バロ。」 / “Wajah yang tidak asing, Baro.” Jin menoleh curiga.

### E04S04 — Kapak dan bilah patah
- 00–10s | Brakka mengangkat kapak, Jin menarik gagang bilah Rai yang masih patah dari ikat pinggang dan mengayun refleks; Baro masuk di antara keduanya. Brakka 「粉砕斧！」 / “Kapak Meremuk!” Hantam lantai, debu tembaga.
- 10–20s | Baro menangkis menggunakan katana tua. Jin ingin maju, Baro berteriak. Baro 「その刃で受けるな！」 / “Jangan menahan dengan bilah itu!”
- 20–30s | Jin melompat menghindar, katana Rai patah tidak berubah. Kapak mengejar, Baro menarik Jin keluar jangkauan; aura tetap hanya ketika duel berjalan.

### E04S05 — Balik Arus
- 00–10s | Brakka melakukan sapuan berat. Baro 「隻眼・逆流！」 / “Mata Tunggal: Balik Arus!” Parry rapat, counter membelokkan kepala kapak, percikan perak.
- 10–20s | Jin masuk dari samping dengan tendangan, Brakka terdorong setengah langkah, menepis Jin dengan gagang kapak. Jin membentur karung di gudang, bahu kiri berdenyut.
- 20–30s | Brakka 「巨人の薙ぎ！」 / “Sapu Raksasa!” Kapak menyapu lebar, mengenai bahu kanan Baro secara dangkal saat ia melindungi Jin. Darah tipis/robekan baru. Baro mundur ke tiang.

### E04S06 — Aku tidak membutuhkannya
- 00–10s | Di balik tiang, duel terhenti sesaat, aura OFF; Brakka mengitari tiang. Baro (menahan sakit) 「武器庫だ。使える刀を取れ。」 / “Gudang senjata. Ambil pedang yang bisa dipakai.”
- 10–20s | Jin menggenggam pedang Rai patah. Jin 「これは父さんの……。」 / “Ini milik Ayah...” Baro (tegas) 「壊れた刃に、お前の命まで預けるな。」 / “Jangan titipkan hidupmu pada bilah yang sudah patah.”
- 20–30s | Jin melihat Baro menekan luka sendiri, gregetan. Baro bangkit menghadang Brakka. Jin berlari ke rak gudang, menyimpan pecahan Rai; aura Baro ON saat blok berikutnya.

### E04S07 — Bilah baru, ingatan lama
- 00–10s | Jin memilih satu katana cadangan baja lurus-lengkung sesuai desain biasa, sarung gelap tanpa motif Rai/Baro; tidak mencampur aset. Ia mengetes genggaman sebentar.
- 10–20s | Jin membuka halaman pertama panduan Rai: diagram pijakan dan gerak melingkar tanpa teks terbakar. Ia mengingat dasar Rai, lalu menutupnya. Jin (lirih) 「父さん……借りるよ。」 / “Ayah... aku akan meminjam yang ini.”
- 20–30s | Ia mengikat gagang patah dan pecahan Rai yang terbungkus di pinggang terpisah dari sarung katana cadangan, kembali dengan katana cadangan di tangan; Baro sedang bertahan. Jin 「バロ、下がれ！」 / “Baro, mundur!” Aura Jin ON saat masuk duel.

### E04S08 — Satu napas
- 00–10s | Jin menangkis kapak dengan katana cadangan, kaki goyah. Baro (tegas) 「足だ、ジン！」 / “Kakimu, Jin!” Jin mengubah pijakan.
- 10–20s | Brakka 「破壊の轟き！」 / “Gemuruh Penghancur!” Kapak menghantam sela batu, pecahan lantai; Jin menghindar dengan pivot, Baro counter.
- 20–30s | Jin melihat lintasan serangan melingkar, mengatur napas; aura tubuh hitam-abu tetap, bilah normal hingga S09. Brakka siap bangkit; Baro mengawasi celah.

### E04S09 — Langkah pertama
- 00–10s | Brakka menerjang; Jin membelokkan kapak dengan tepi katana, gerakan kaki stabil. Mata merah fokus. Baro menahan diri tidak menghalangi.
- 10–20s | Jin (seruan jelas) 「黄昏の斬撃、第一歩、満月！」 / “Tebasan Senja.. Langkah Pertama : Bulan Purnama!” Bilah API MERAH; pivot dan satu tebasan melingkar memotong tali pengikat pelindung Brakka, menyayat lengan kapaknya. Jejak lingkaran merah. Api OFF segera setelah selesai.
- 20–30s | Kapak jatuh terlepas, Brakka mundur, darah lengan terlihat. Jin terhengah, biaya stamina terasa, bilah normal. Jin (kaget kecil) 「……できた。」 / “...Aku berhasil.” Baro menahan serangan terakhir lawan, tidak menambah jurus.

### E04S10 — Tidak perlu menghabisinya
- 00–10s | Baro memukul gagang kapak yang hendak diraih Brakka, Jin mendekat. Brakka jatuh, Jin melucuti sisa senjata. Aura lawan OFF.
- 10–20s | Jin hampir mengayun lagi, Baro (tegas) 「もう武器はない。」 / “Dia sudah tak bersenjata.” Jin berhenti, aura OFF. Brakka (terengah) 「甘いな……。」 / “Lemah hati...”
- 20–30s | Jin dan Baro mengikat Brakka dengan rantai bengkel, meletakkan kapak di luar jangkauan, membuka panel L2. Baro meringis; Jin menoleh ke bahu kanan Baro.

### E04S11 — Perjanjian kecil
- 00–10s | Panel terbuka, pintu L3 terdengar. Jin menatap tangga, lalu Baro yang membalut bahu kanan dengan kain. Jin menghentikan langkah.
- 10–20s | Jin (canggung) 「その傷、俺のせいだ。」 / “Luka itu gara-garaku.” Baro (menyindir ringan) 「お前が重いせいだよ。」 / “Karena kau berat saja.”
- 20–30s | Jin tersenyum pertama kali sejak tragedi, menyerahkan kain. Jin 「外に出たら、飯くらい奢る。」 / “Kalau keluar nanti, aku traktir makan.” Baro 「覚えとく。」 / “Aku ingat itu.” Brakka mengangkat kepala, memotong suasana.

### E04S12 — Tuduhan
- 00–10s | Brakka yang terikat menatap Baro. Brakka (tertawa getir) 「今さら人助けか。」 / “Baru sekarang kau menolong orang?”
- 10–20s | Brakka 「カラのために、何人犠牲にした？」 / “Berapa banyak orang yang kau korbankan untuk KARA?” Jin membeku, menoleh ke Baro.
- 20–30s | Jin (suara rendah) 「どういう意味だ、バロ。」 / “Apa maksudnya, Baro?” Baro tidak menjawab, berbalik ke tangga. Jin memegang sarung pedang, mengikuti dengan curiga. Overlay TO BE CONTINUED 27–30s.

# EPISODE 05 — Rantai Masa Lalu
Arena L3: penjara labirin, kanal lantai, jeruji, rantai asli terhubung borgol Kairn; kamera tracking menyusur besi, jangan mengubah ke arena forge. Musik original rantai ritmis, ruang sunyi, konflik.

### E05S01 — Pertanyaan tanpa jawaban
- 00–10s | Jin mengikuti Baro menaiki tangga L3. Jin (dingin) 「さっきの話、答えてくれ。」 / “Jawab soal tadi.” Baro terus berjalan.
- 10–20s | Baro (lelah) 「ここを抜けてからだ。」 / “Setelah melewati tempat ini.” Jin 「またそれか。」 / “Itu lagi.”
- 20–30s | Baro berhenti ketika suara rantai bergema; keduanya melihat jalur sel ke kiri dan kanan. Baro 「音を立てるな。」 / “Jangan bersuara.” Lampu jeruji berkedip; aura OFF.

### E05S02 — Mereka masih menunggu
- 00–10s | Jin mendekati sebuah sel, dua tawanan dewasa di dalam. Jin (menenangkan) 「もう少し待ってくれ。」 / “Tunggu sedikit lagi.”
- 10–20s | Tawanan (gentar) 「鎖の男が鍵を持ってる。」 / “Pria berantai memegang kuncinya.” Baro mengamati jejak pada lantai.
- 20–30s | Baro mengangkat jari memberi isyarat diam; rantai merayap dari lorong, tetap terlihat tersambung ke dua borgol Kairn. Jin menghunus katana cadangan.

### E05S03 — Sang penawan
- 00–10s | Kairn muncul di depan jeruji, mantel teal, rantai di kedua tangan. [Name card KAIRN | PENJAGA LANTAI 3.] Kairn (senyum tipis) 「帰ってきたか、バロ。」 / “Akhirnya kau kembali, Baro.”
- 10–20s | Jin menatap Baro. Kairn 「今度は誰を売る？」 / “Kali ini siapa yang akan kau jual?” Baro (menggeram) 「黙れ。」 / “Diam.”
- 20–30s | Kairn menyeret rantai, Jin dan Baro menempatkan diri berjauhan. Kairn menyerang di detik akhir; aura teal, perak, hitam-abu ON.

### E05S04 — Rantai Menjalar
- 00–10s | Kairn 「這い鎖！」 / “Rantai Menjalar!” Sapuan rantai rendah, Jin melompat, Baro menangkis ujung kait dengan katana.
- 10–20s | Kairn menarik rantai kembali melalui pilar, menciptakan perubahan arah. Baro 「無音の足跡！」 / “Jejak Sunyi!” Langkah pendek ke sudut, counter perak, gores lengan Kairn.
- 20–30s | Kairn memutar rantai ke Jin, memaksa Jin masuk lorong sisi kiri. Jeruji pengaman turun di antara Jin dan Baro karena mekanisme lantai; tidak teleport. Jin terpisah.

### E05S05 — Suara dari seberang jeruji
- 00–10s | Jin terhenti di lorong gelap. Kairn mengulur bagian rantai melalui celah jeruji, memasang ancaman tanpa memindah borgol. Jin menangkis; Baro di sisi lain.
- 10–20s | Kairn (licik) 「そいつの過去を知っているか？」 / “Kau tahu masa lalunya?” Jin 「……何が言いたい。」 / “...Apa maksudmu?”
- 20–30s | Baro (berteriak) 「聞くな、ジン！」 / “Jangan dengarkan, Jin!” Kairn tertawa dan menarik rantai dengan momentum; Jin kehilangan fokus, mundur.

### E05S06 — Jeratan Baja
- 00–10s | Kairn 「鋼の拘束！」 / “Jeratan Baja!” Rantai melilit sebagian bilah cadangan; Jin menahan dengan tangan kanan, tidak kehilangan pedang.
- 10–20s | Saat Jin melepaskan bilah, kait menggores lengan bawah kiri anatomis, darah tipis, perban bahu tetap. Jin (meringis) 「くっ！」 / “Kh!”
- 20–30s | Jin memutar bilah dan menggeser lingkaran rantai dari pelindung gagang, bilah bebas; tidak memegang kait dengan tangan telanjang. Baro menendang tuas jeruji dari sisi lain dan memaksa celah terbuka, lengan kanan kena rantai hingga lecet. Kairn mundur dengan rantai tetap utuh.

### E05S07 — Lingkaran Sang Penawan
- 00–10s | Kairn 「囚人の輪！」 / “Lingkaran Sang Penawan!” Gerakan dua sisi rantai mengurung Jin dekat dinding dengan pola teal.
- 10–20s | Baro masuk dan menahan kait dengan katana, Jin menunduk. Baro (keras) 「下がれ！」 / “Mundur!” Rantai mengguncang tangan Baro yang terluka.
- 20–30s | Jin memandang Baro terpukul dan tersandung; ia mencoba membantu, tapi Kairn terus menarik rantai, aura aktif. Posisi terjaga, kamera wide agar jalur rantai terbaca.

### E05S08 — Membaca celah
- 00–10s | Baro membaca putaran lawan. Baro 「隻眼の静寂！」 / “Hening Bermata Satu!” Tangkis presisi, satu counter perak menepis kait dari garis Jin.
- 10–20s | Jin bergerak melintasi celah dengan katana normal, menahan rantai pada pilar. Baro 「今だ、ジン！」 / “Sekarang, Jin!”
- 20–30s | Jin pivot, menyiapkan tebasan. Kairn menarik kuat dari kedua borgol, cincin rantai tegang. Jin memusatkan pandangan pada pengunci di pilar.

### E05S09 — Bulan di antara jeruji
- 00–10s | Jin menjaga kaki agar tetap stabil meski bahu/lengan kiri sakit; Kairn menarik, Baro mendorong jeruji lepas.
- 10–20s | Jin 「黄昏の斬撃、第一歩、満月！」 / “Tebasan Senja.. Langkah Pertama : Bulan Purnama!” API MERAH; tebas melingkar menepis rantai dari kait pilar dan membentur borgol pengendali tanpa memutus mata rantai, Kairn jatuh, luka dangkal lengan terlihat. Api OFF.
- 20–30s | Rantai terlepas dari kendali, masih tersambung ke borgol lawan yang tidak aktif. Jin terengah, Baro mengambil kunci dan menahan Kairn. Aura OFF ketika duel selesai.

### E05S10 — Orang di balik jeruji
- 00–10s | Baro melucuti kait dan memborgol Kairn ke tiang penjara dengan rantainya sendiri; tidak melukai lagi. Jin membuka sel menggunakan kunci.
- 10–20s | Tawanan bangkit, berterima kasih. Jin 「歩けるか？」 / “Bisa berjalan?” Tawanan 「ああ……ゆっくりなら。」 / “Iya... kalau pelan.”
- 20–30s | Mereka menuju ruang sel pusat, luka masih ada. Seorang tawanan lain melihat Baro, tubuhnya mundur ketakutan. Tawanan 「お前……。」 / “Kau...”

### E05S11 — Saksi yang mengenalinya
- 00–10s | Tawanan yang mendengar kesepakatan saat ditahan menatap penutup mata Baro, tangannya gemetar. Tawanan (marah) 「あいつだ！ カラに情報を渡した男だ！」 / “Dia! Pria yang memberikan informasi kepada KARA!”
- 10–20s | Jin menatap Baro. Jin 「何の情報だ。」 / “Informasi apa?” Baro menunduk, tidak menatap mata Jin.
- 20–30s | Tawanan (menahan tangis) 「ライの隠れ場所だ！」 / “Tempat persembunyian Rai!” Kamera push-in mata merah Jin, tangan meraih gagang katana.

### E05S12 — Katakan itu bohong
- 00–10s | Jin melangkah dekat Baro, katana tetap tersarung. Semua aura OFF karena tidak menyerang. Jin (gemetar) 「嘘だろ、バロ。」 / “Itu bohong, kan, Baro?”
- 10–20s | Baro membuka mulut, berhenti, lalu menatap Jin. Baro (pelan) 「……嘘じゃない。」 / “...Itu bukan kebohongan.”
- 20–30s | Jin terdiam, napas memburu, tidak menarik pedang. Ia memegang syal merah, berbalik ke lorong, Baro tidak mengejar seketika. Close-up wajah Jin tersayat rasa dikhianati. Overlay TO BE CONTINUED 27–30s.

# EPISODE 06 — Sekutu yang Tak Terduga
Emosi: pengkhianatan, konflik, kerja sama, rahasia. Area sel pusat/L3 dan koridor penghubung L4. Musik original nada cello rendah, jeda tanpa score saat pengakuan.

### E06S01 — Yang kau tukarkan
- 00–10s | Jin berhenti, berbalik ke Baro, tangan mengepal. Jin (marah tertahan) 「父さんの居場所を、なぜ売った！」 / “Kenapa kau menjual lokasi Ayahku!”
- 10–20s | Baro (jujur, berat) 「捕虜を助けるため、カラと取引した。」 / “Aku membuat perjanjian dengan KARA untuk menyelamatkan tawanan.” Jin 「そのために、俺の村を？」 / “Demi itu, desaku?”
- 20–30s | Baro menatap deretan tawanan. Baro 「村には手を出さない約束だった。破られた。」 / “Mereka berjanji tidak menyentuh desa. Janji itu dilanggar.” Jin mundur, napas tajam. Tidak ada duel.

### E06S02 — Tidak cukup dengan maaf
- 00–10s | Baro (penuh sesal) 「ライは俺を信じていた。裏切ったのは俺だ。」 / “Rai mempercayaiku. Akulah yang mengkhianatinya.” Jin meremas syal.
- 10–20s | Baro (menyesal) 「止めに行ったが、遅かった。」 / “Aku mencoba menghentikannya, tapi terlambat.” Jin (menahan tangis) 「それで済むと思うか？」 / “Kau pikir itu sudah cukup?”
- 20–30s | Baro 「許せとは言わない。」 / “Aku tak meminta dimaafkan.” Jin 「もうついてくるな。」 / “Jangan ikut aku lagi.” Ia berbalik, pergi menuju sel pusat dengan katana cadangan tersarung. Baro tetap di samping tawanan.

### E06S03 — Tombak di lorong
- 00–10s | Jin berbelok dan hampir ditusuk tombak karena disangka pasukan. Sena menghentikannya sebelum benar-benar menyerang; tidak ada aura atau kontak. [Name card SENA | PEJUANG TOMBAK.] Sena (waspada) 「カラか？」 / “Kau KARA?”
- 10–20s | Jin 「違う。村の人を助けに来た。」 / “Bukan. Aku datang menyelamatkan warga desaku.” Sena menurunkan tombak.
- 20–30s | Goro muncul mengangkat palu dan kunci celah pintu. [Name card GORO | PEJUANG PALU.] Goro (menggerutu) 「話はあとだ。扉が閉まる。」 / “Ngobrol nanti. Pintunya akan tertutup.” Jin mengikuti.

### E06S04 — Satu luka lagi
- 00–10s | Ruang kecil: Lila sedang membaca pelat kontrol, tombak pendek disandarkan. [Name card LILA | PEMBACA MEKANISME MENARA.] Lila (fokus) 「ここの印が鍵になってる。」 / “Tanda ini adalah kuncinya.”
- 10–20s | Sena melihat lengan bawah kiri Jin, membalut luka tanpa mengganti mantel. Sena (praktis) 「押さえて。まだ血が出てる。」 / “Tekan ini. Masih berdarah.” Jin 「……ありがとう。」 / “...Terima kasih.”
- 20–30s | Goro mengangkat palu, Lila memegang tangan Goro agar tidak menghancurkan pelat. Lila 「叩かないで！」 / “Jangan dipukul!” Goro (muka manyun) 「まだ何もしてねえよ。」 / “Aku belum melakukan apa-apa.” Jin tersenyum kecil; bunyi alarm.

### E06S05 — Sel pusat terkunci
- 00–10s | Pintu-pintu besi mulai turun dari langit-langit karena sistem keamanan KARA. Tawanan panik. Lila menunjuk jalur servis.
- 10–20s | Lila 「あっちの床板、開けられる！」 / “Panel lantai di sana bisa dibuka!” Sena 「ゴロ、扉を押さえて！」 / “Goro, tahan pintunya!”
- 20–30s | Goro mengganjal pintu dengan palu tanpa aura (bukan duel), Jin mengangkat panel; suara langkah pasukan, Sena memasang posisi tombak. Aura ON ketika prajurit muncul di akhir.

### E06S06 — Mereka datang lagi
- 00–10s | Pasukan KARA menyerbu. Sena 「雷の槍！」 / “Tombak Kilat!” Tusuk cepat menepis senjata prajurit, tidak mengenai tawanan.
- 10–20s | Jin melindungi Lila di panel, blok dengan katana biasa. Goro menghalangi prajurit dengan palu. Goro 「通すかよ！」 / “Takkan kubiarkan lewat!”
- 20–30s | Sena mendorong pasukan mundur, kamera whip pan mengikuti tombak. Lila membuka dua pengunci, satu macet; Baro terlihat di koridor jauh melindungi tawanan lain.

### E06S07 — Jarum Embun
- 00–10s | Satu prajurit menghalangi panel. Lila mengambil tombak pendek. Lila 「露の針！」 / “Jarum Embun!” Tusuk cepat ke senjata prajurit, percik sian, tidak menunjukkan jurus raksasa.
- 10–20s | Tangan Lila lecet saat memegang tepi panel. Jin menahan serangan berikutnya dengan katana. Jin (cepat) 「リラ、開けて！」 / “Lila, buka!” Lila 「わかってる！」 / “Aku tahu!”
- 20–30s | Panel terbuka, tawanan melintas. Goro menggeser palu sebagai penghalang. Baro mendekat dari sisi lain dengan lengan kanan sudah dibalut saat jeda perjalanan; perban lama di bahu kanan masih terlihat, lecet tidak menghilang. Jin melihatnya, ragu.

### E06S08 — Benteng kecil
- 00–10s | Goro 「焔鉄の盾！」 / “Benteng Besi Membara!” Blok palu dan dorong balik dua prajurit, busur jingga/debu. Sena menahan sayatan, luka dangkal lengan kanan, tetesan darah.
- 10–20s | Sena 「蒼風薙ぎ！」 / “Sapu Angin Biru!” Sapuan tombak menyisihkan senjata musuh; Jin menahan prajurit lain.
- 20–30s | Baro dari belakang menyelamatkan tawanan yang tersandung; Jin melihat dan secara refleks membantu membuka ruang. Pasukan jatuh/dilucuti; mereka mundur, aura OFF saat pintu menutup.

### E06S09 — Tidak sendirian
- 00–10s | Kelompok berada di ruang servis sementara, Lila membalut telapaknya, Sena membalut lengan kanan. Goro mengatur napas; tawanan diberi air.
- 10–20s | Jin melihat Baro duduk jauh, kelelahan. Sena (tenang pada Jin) 「一人で全員は守れないよ。」 / “Kau tak bisa melindungi semua orang sendirian.” Jin (keras kepala) 「わかってる。」 / “Aku tahu.”
- 20–30s | Goro (santai) 「なら、荷物くらい分けろ。」 / “Kalau begitu, bagi saja bebannya.” Ia mengambil kantong air dari Jin. Jin melirik Baro, wajah melunak sedikit.

### E06S10 — Belum memaafkan
- 00–10s | Jin menghampiri Baro, menyerahkan air. Jin (datar) 「勘違いするな。許したわけじゃない。」 / “Jangan salah paham. Aku belum memaafkanmu.”
- 10–20s | Baro menerima botol. Baro (pelan) 「ああ。」 / “Iya.” Jin 「でも、あの人たちを助けるまで来てくれ。」 / “Tapi ikutlah sampai orang-orang itu selamat.”
- 20–30s | Baro mengangguk. Baro 「わかった。」 / “Baik.” Keduanya berdiri. Lila menunjuk roda panel L3, tawanan mengikuti ke koridor penghubung sementara pintu penjara diamankan.

### E06S11 — Catatan lama
- 00–10s | Lila membaca rak arsip di ruang kontrol L3, menemukan lembar pembangunan menara. Goro membuka pintu tangga L4 melalui panel.
- 10–20s | Lila (heran) 「これ、建設当時の記録だ。」 / “Ini catatan saat menara dibangun.” Sena mendekat. Sena 「何か見つけた？」 / “Menemukan sesuatu?”
- 20–30s | Lila menunjuk dua nama dalam daftar; kartu arsip tidak perlu teks selama render, overlay "VORGAN / RAI" singkat sesudah render sebagai teks dokumen, bukan name card debut baru. Jin tiba, matanya fokus; musik berhenti.

### E06S12 — Nama yang tidak seharusnya ada
- 00–10s | Lila membaca nama satu per satu. Lila 「ヴォルガン……それと、ライ。」 / “Vorgan... dan Rai.” Jin menelan ludah.
- 10–20s | Jin (tidak percaya) 「父さんが……この塔を？」 / “Ayahku... membangun menara ini?” Baro membuang tatapan.
- 20–30s | Jin mengambil dokumen dengan tangan kanan, kiri dibalut. Dari tangga L4, pantulan cahaya kuil muncul. Sena mengantar tawanan di belakang. Jin berjalan menuju tangga. Overlay TO BE CONTINUED 27–30s.

# EPISODE 07 — Bayangan Sang Ayah
L4: kuil/catatan, cermin kusam dan lentera indigo. Musik original string gelisah dan denting pedang. Seluruh tawanan menunggu di koridor terlindung bersama Goro, Sena dan Lila; Jin/Baro masuk ruang duel. Zerath hanya menciptakan ilusi bayangan yang tidak memiliki tubuh fisik kedua.

### E07S01 — Kuil yang tertutup
- 00–10s | Kelompok muncul dari tangga, pilar kuil dan lukisan menara masa lampau. Goro menuntun tawanan ke ceruk aman. Goro (pelan) 「ここで待ってろ。」 / “Tunggu di sini.”
- 10–20s | Jin menatap dokumen, mengangkatnya ke Baro. Jin (tertahan) 「父さんも、カラだったのか。」 / “Ayahku juga KARA?” Baro 「昔のことだ。」 / “Itu masa lalu.”
- 20–30s | Sena berjaga di pintu, Lila mengamati arsip. Jin menuju tengah kuil bersama Baro, bunyi sarung katana dari ujung pilar. Aura OFF sampai lawan menyerang.

### E07S02 — Zerath
- 00–10s | Zerath berdiri di depan ruang arsip, katana ungu, kepala sesuai sheet dengan ornamen bentuk sabit. [Name card ZERATH | PENJAGA LANTAI 4.] Zerath (tenang) 「その構え……ライのものか。」 / “Kuda-kuda itu... milik Rai?”
- 10–20s | Jin 「父さんの何を知ってる。」 / “Apa yang kau ketahui tentang Ayahku?” Zerath 「本人から聞けばよかったのにな。」 / “Seharusnya kau tanyakan langsung padanya.”
- 20–30s | Jin menahan amarah, menghunus katana cadangan. Zerath menurunkan katana ke posisi menyerang. Baro berdiri di pinggir, tidak ikut duel kecuali jika Jin terancam. Aura Jin dan Zerath ON.

### E07S03 — Duet Bayangan
- 00–10s | Zerath 「影の二重奏！」 / “Duet Bayangan!” Siluet ilusi menyerang berselang dengan tubuh asli; hanya bilah asli menimbulkan kontak. Jin menangkis salah arah.
- 10–20s | Jin memutar kaki, menemukan bilah asli melalui denting logam. Zerath (dingin) 「怒りで目が曇っている。」 / “Kemarahan membutakan matamu.”
- 20–30s | Jin menyerang bayangan yang menghilang; Zerath counter, Jin menggeser tubuh dan tergores tipis di ujung mantel tanpa luka baru. Kamera orbit dari tubuh asli ke ilusi yang pudar.

### E07S04 — Kebohongan yang nyaman
- 00–10s | Duel berhenti sejenak, kedua katana terpisah; aura tetap rendah karena kuda-kuda aktif. Zerath (menekan) 「ライも、この塔に人を連れてきた。」 / “Rai juga pernah membawa orang ke menara ini.”
- 10–20s | Jin (marah) 「嘘をつくな！」 / “Jangan berbohong!” Ia menebas tergesa. Zerath 「偽りの反射！」 / “Pantulan Palsu!” Ilusi dari cermin membuat Jin salah arah.
- 20–30s | Baro (dari sisi, tegas) 「ジン、足元を見ろ！」 / “Jin, lihat pijakanmu!” Jin berhenti, memperhatikan bayangan kaki yang benar.

### E07S05 — Arsip yang tidak dibakar
- 00–10s | Parallel cut jelas: Lila menyelinap di ruang arsip yang terbuka karena duel, Sena menjaga tawanan. Lila membalik lembar log dengan tangan diperban; diagram proyek menyebut pertahanan benteng sebelum eksperimen energi kehidupan.
- 10–20s | Lila (kaget) 「最初の実験で、人が死んでる。」 / “Seseorang tewas dalam eksperimen pertama.” Sena 「続きは？」 / “Lanjutannya?”
- 20–30s | Lila menemukan catatan penghentian yang ditandatangani Rai (overlay teks ringkas pascaproduksi, tanpa generator teks). Lila 「ライが中止を求めてる……。」 / “Rai meminta proyek dihentikan...” Ia berbalik memanggil Jin.

### E07S06 — Takhta Kembar
- 00–10s | Cut kembali duel. Zerath 「双影の玉座！」 / “Takhta Kembar!” Dua bayangan simetris, satu bilah nyata dari sudut kanan; Jin menahan satu, luka kecil paha kanan saat menghindar.
- 10–20s | Jin menahan napas, darah menitik, melihat bayangan kaki asli menekan debu. Jin (fokus) 「そこだ。」 / “Di situ.”
- 20–30s | Jin menangkis tubuh nyata, menyayat lengan pedang Zerath (darah tipis); ilusi pecah, keduanya masih berdiri. Baro mengamati paha kanan Jin.

### E07S07 — Mata tidak sama dengan hati
- 00–10s | Zerath menekan serangan, Jin melangkah ke sisi dengan footwork Rai. Cermin pecah akibat benturan biasa, tidak menciptakan klon.
- 10–20s | Lila (offscreen, tegas) 「ジン！ 記録を見つけた！」 / “Jin! Aku menemukan catatannya!” Jin menahan katana lawan, tidak berbalik membabi buta.
- 20–30s | Jin mengalihkan bilah Zerath ke samping, mendorongnya mundur dengan kaki stabil. Zerath kehilangan pijakan; Jin siap satu serangan terarah.

### E07S08 — Bulan Purnama di kuil
- 00–10s | Zerath menerjang, Jin memutar poros, mengarahkan tebasan pada bilah dan lantai kosong, bukan tawanan.
- 10–20s | Jin 「黄昏の斬撃、第一歩、満月！」 / “Tebasan Senja.. Langkah Pertama : Bulan Purnama!” API MERAH, lintasan bundar menepis katana Zerath dari genggaman; Zerath jatuh, api OFF. Jin terengah.
- 20–30s | Jin mengarahkan bilah ke tanah, tidak membunuh lawan tak bersenjata. Zerath mengangkat tangan. Zerath (getir) 「……負けたよ。」 / “...Aku kalah.” Aura semua OFF. Baro mengambil katana Zerath agar aman.

### E07S09 — Jawaban yang tidak diinginkan
- 00–10s | Zerath duduk terluka, Baro mengawasi, Lila menyerahkan catatan. Jin memandang catatan; mantel robek/luka tetap.
- 10–20s | Zerath (jujur) 「ライは塔を止めた。最初の犠牲を見てな。」 / “Rai menghentikan menara setelah melihat korban pertama.” Jin 「じゃあ、あいつは……。」 / “Lalu Vorgan...”
- 20–30s | Zerath 「命より力を選んだ。」 / “Dia memilih kekuatan di atas nyawa.” Jin menutup mata, teringat tangan Rai di E02 (gambar bisu sesaat). Aura OFF.

### E07S10 — Kesalahan ayah
- 00–10s | Jin menatap dokumen penghentian, mencengkeramnya. Jin (berat) 「父さんは、最初は止めなかったんだな。」 / “Awalnya Ayah tidak menghentikannya, ya.”
- 10–20s | Baro (tenang) 「間違えた。でも、引き返した。」 / “Dia pernah salah. Tapi dia memilih memperbaikinya.” Jin menatap Baro, memproses kesamaan mereka.
- 20–30s | Zerath menyerahkan kunci ruang kontrol, tidak dibebaskan untuk melawan. Zerath 「上の記録も見ろ。」 / “Lihat juga catatan di atas.” Goro mengamankan penjaga dan panel L4; pintu menuju L5 membuka.

### E07S11 — Peta aliran
- 00–10s | Lila membuka peta mekanisme; diagram saluran calon aliran dari sel ke inti; indikator kini hanya siaga, cadangan lama yang menyalakan mesin. Peta juga menunjukkan kode biru pengunci akses, putih penyangga keselamatan, merah panel pemutus inti. Tidak ada aura karakter. Sena membawa tawanan masuk.
- 10–20s | Lila (takut) 「牢から、核へ流れてる。」 / “Alirannya dari penjara menuju inti.” Sena 「何が？」 / “Aliran apa?”
- 20–30s | Lila menelusuri diagram, menunjuk simbol denyut jantung. Lila 「人の命だ……。」 / “Nyawa manusia...” Kamera mendekati ketakutan tawanan.

### E07S12 — Bukan tahanan biasa
- 00–10s | Jin melihat warga desa berpegangan tangan. Goro menutup pintu koridor dan menaruh air. Lila (tegas walau takut) 「捕虜は燃料にされる。」 / “Para tawanan akan dijadikan bahan bakar.”
- 10–20s | Jin (cemas) 「止める方法は？」 / “Bagaimana menghentikannya?” Lila 「出口は五階。制御室は六階、核は七階。」 / “Pintu keluar di lantai lima. Kontrol di enam, inti di tujuh.”
- 20–30s | Baro menarik Jin agar bergerak; mereka membantu tawanan menuju tangga L5. Melalui celah langit menara, langit masih gelap tetapi membiru. Overlay TO BE CONTINUED 27–30s.

# EPISODE 08 — Harga Sebuah Kekuatan
L5: benteng/jembatan internal, jalur servis ke luar, ruang tunggu tawanan. Musik original perkusi berat lalu motif harapan, alarm mekanisme bukan soundtrack lama.

### E08S01 — Pintu yang menuju pulang
- 00–10s | Kelompok naik ke lantai benteng; dari jendela tinggi tampak langit prafajar. Jalur servis di bawah gerbang, tawanan menunggu. Lila (lega) 「外へ続いてる！」 / “Jalurnya menuju luar!”
- 10–20s | Jin memandang tangga atas. Jin 「俺が先に上へ行く。」 / “Aku akan naik dulu.” Sena (tegas) 「待って。まだ全員出てない。」 / “Tunggu. Belum semuanya keluar.”
- 20–30s | Jin menegang, Goro menahan kelompok. Goro 「急ぐのはわかる。でもまず足を見ろ。」 / “Aku tahu kau buru-buru. Tapi lihat kakimu dulu.” Jin menatap luka paha kanan.

### E08S02 — Jangan semuanya diambil
- 00–10s | Sena membalut paha kanan Jin, tidak menyembuhkan luka; Jin memperhatikan lipatan panduan dua bentuk berikutnya (diagram kombinasi beruntun dan satu garis tebasan; belum ada api). Goro dan Lila memeriksa tawanan. Jin (tidak sabar) 「夜明けまで時間がない。」 / “Waktu sebelum fajar tinggal sedikit.”
- 10–20s | Sena (mata tajam) 「だからって、この人たちを置いていくの？」 / “Lantas kau akan meninggalkan mereka?” Jin 「ヴォルガンを倒せば……。」 / “Kalau Vorgan dikalahkan...”
- 20–30s | Sena 「それまで誰が守る？」 / “Sampai saat itu siapa yang melindungi mereka?” Jin terdiam. Baro tidak menengahi langsung, hanya membantu tawanan berdiri.

### E08S03 — Penjaga perisai
- 00–10s | Dargus muncul di jembatan dengan perisai raksasa, mantel olive-kuningan. [Name card DARGUS | PENJAGA LANTAI 5.] Dargus (resmi) 「通行許可のない者は戻れ。」 / “Tanpa izin melintas, kembali.”
- 10–20s | Sena 「この人たちは何もしてない。」 / “Orang-orang ini tidak bersalah.” Dargus 「塔の命令だ。」 / “Itu perintah menara.”
- 20–30s | Jin maju menghunus katana cadangan; Dargus mengangkat perisai, Goro dan Sena ikut bersiap. Tawanan/Lila mundur ke ceruk aman. Aura aktif sesuai petarung.

### E08S04 — Tameng Benteng
- 00–10s | Dargus 「城塞の盾！」 / “Tameng Benteng!” Menahan tebasan Jin, percik kuningan; Goro memukul sisi perisai, recoil berat.
- 10–20s | Sena 「天牙連突！」 / “Taring Langit Beruntun!” Tusukan dan putaran tombak beruntun dari sisi; Dargus memutar perisai menahan. Jin menghindar sapuan, meringis paha.
- 20–30s | Dargus 「城壁押し！」 / “Dorong Benteng!” Dorongan perisai menyapu Jin dan Goro; mereka mundur ke jembatan, Goro menahan Jin agar tidak jatuh.

### E08S05 — Pintu atau lawan
- 00–10s | Baro mengamankan tawanan bersama Lila. Seorang tawanan terpeleset dekat tepi lorong, Jin melihat dari arena.
- 10–20s | Jin punya peluang menyerang sisi Dargus, tetapi meninggalkannya untuk menarik tawanan menjauh. Jin (memanggil) 「手を！」 / “Ulurkan tanganmu!”
- 20–30s | Dargus menghentikan sejenak dorongannya, terkejut. Jin menarik tawanan ke Lila. Goro mengambil posisi menutup jalur lawan. Aura Jin OFF saat menyelamatkan, ON lagi ketika Dargus bersiap menyerang.

### E08S06 — Benteng tak tergoyah
- 00–10s | Dargus 「不動の城塞！」 / “Benteng Tak Tergoyah!” Blok-dorong beruntun, jejak geometris kuningan. Goro menahan bobot, bahu kiri tergores tepi perisai, darah.
- 10–20s | Goro 「炎の槌！」 / “Palu Bara!” Hantaman palu ke perisai menghasilkan percikan jingga, debu; Dargus terdorong namun masih kokoh.
- 20–30s | Sena menutup sisi, katana Jin mengalihkan perisai. Lila melihat pengunci gerbang dan pelat perintah baru yang menyala. Kamera cut ke Lila, bukan aura.

### E08S07 — Perintah yang salah
- 00–10s | Jin menangkis tepi perisai, counter dangkal mengenai pergelangan Dargus; darah tipis, Dargus tidak jatuh. Lila (teriak) 「命令書がある！」 / “Ada surat perintah!”
- 10–20s | Lila membaca pelat baru/arsip (overlay seperlunya), menunjukkan bahwa bahkan penjaga yang terluka dapat dialirkan ke inti. Lila 「負傷した兵も燃料にするって！」 / “Prajurit terluka pun akan jadi bahan bakar!”
- 20–30s | Dargus menurunkan perisai, semua berhenti menyerang, aura OFF. Dargus (tidak percaya) 「……そんな命令は聞いていない。」 / “...Aku tidak pernah diberi tahu soal perintah itu.” Ia menatap tanda otoritas Vorgan.

### E08S08 — Pilihan penjaga
- 00–10s | Sena menunjukkan dokumen asli dari kuil: pengorbanan manusia. Dargus memandang para tawanan, melihat anak dan warga tua ketakutan.
- 10–20s | Dargus (lirih) 「守るための塔だと、聞かされていた。」 / “Aku diberi tahu menara ini dibuat untuk melindungi.” Jin 「なら、今守ってくれ。」 / “Kalau begitu, lindungi mereka sekarang.”
- 20–30s | Dargus menatap perisai, menyarungkannya ke posisi non-fight, membuka mekanisme gerbang evakuasi dan pengunci tangga L6 pada panel yang ia jaga. Luka pergelangan masih terlihat. Pintu bergerak; Jin menurunkan katana.

### E08S09 — Jalan pulang
- 00–10s | Dargus membantu mengangkat penghalang gerbang; Goro membalut bahu kiri, Sena mengarahkan antrean. Lila membalut pergelangan Dargus.
- 10–20s | Baro (kepada Jin, lega kecil) 「やるじゃないか。」 / “Lumayan juga kau.” Jin (canggung) 「……飯はまだ奢らないぞ。」 / “...Aku belum akan mentraktirmu.”
- 20–30s | Baro tertawa pendek. Baro 「しつこいな。」 / “Masih saja.” Tawanan pertama masuk jalur servis panjang yang turun ke kaki menara; kelompok terluka akan berjalan lebih lambat. Pintu L5 adalah awal jalur, belum berarti mereka sudah sampai luar. Jin melihat mereka pergi, ekspresi sedikit lega.

### E08S10 — Alarm dari atas
- 00–10s | Parallel cut: lantai 6, Gazan berdiri di ruang mesin dengan greatsword raksasa merah-hitam. [Name card GAZAN | PENJAGA LANTAI 6.] Ia melihat pelat yang menunjukkan pembukaan jalur.
- 10–20s | Gazan (dingin) 「逃がすと思ったか。」 / “Kalian pikir aku akan membiarkan mereka kabur?” Ia mengaktifkan panel penguncian jarak jauh (mekanisme fantasi lingkungan, bukan skill).
- 20–30s | Cut lantai 5: alarm meraung, gerbang mulai turun perlahan. Dargus mengganjal perisai, Goro membantu dengan palu. Tawanan berhenti, Lila panik membaca pelat di samping tabung komunikasi mekanis menuju ruang kontrol L6/L7 dan pos dekat pintu keluar.

### E08S11 — Ruang kontrol
- 00–10s | Lila memeriksa catatan dan panel. Lila (menunjukkan diagram) 「六階の青い印が遠隔錠よ！」 / “Tanda biru di lantai enam adalah pengunci jarak jauh!” Sena mendorong tawanan bergerak.
- 10–20s | Jin 「俺が止める。」 / “Aku yang akan menghentikannya.” Baro menepuk bahunya yang tidak terluka.
- 20–30s | Baro 「一人で行くな。俺も行く。」 / “Jangan pergi sendiri. Aku ikut.” Lila menunjukkan tanda putih penyangga keselamatan pada diagram; Sena mengangguk, menjaga jalur. Jin menatapnya, mereka berlari ke tangga L6.

### E08S12 — Waktu semakin habis
- 00–10s | Sena (kepada Jin dari kejauhan) 「こっちは任せて！」 / “Serahkan bagian sini padaku!” Goro menahan gerbang bersama Dargus, pergelangan/bahu tetap dibalut.
- 10–20s | Jin dan Baro naik, angin dari celah menara membawa cahaya prafajar. Baro (sambil terengah) 「間に合うぞ。」 / “Kita masih sempat.”
- 20–30s | Mereka mencapai ambang ruang mesin; Gazan mengangkat greatsword dari tengah arena. Gazan 「一人も出さん。」 / “Takkan kubiarkan satu pun keluar.” Pintu besi menutup di belakang mereka. Overlay TO BE CONTINUED 27–30s.

# EPISODE 09 — Perpisahan
L6: ruang mesin pengendali, rantai panel lingkungan, jembatan sempit dan roda mekanis, terhubung jalur L5. Original score ketat, berhenti saat percakapan Baro. Senjata Jin masih cadangan hingga S08, pedang Baro utuh. Pintu L5 turun lewat sistem L6; harus dimatikan permanen.

### E09S01 — Gazan menghadang
- 00–10s | Jin dan Baro berdiri di ambang, Gazan menghambat panel kontrol di belakangnya. Gazan (angkuh) 「逃げた連中は、塔の財産だ。」 / “Orang-orang yang kabur itu milik menara.”
- 10–20s | Jin (muak) 「人を物みたいに言うな。」 / “Jangan bicara seakan manusia itu benda.” Baro mengamati panel di sisi.
- 20–30s | Gazan mengangkat greatsword, melempar ancaman dengan ayunan berat; Jin dan Baro menghunus katana, aura ON. Kamera rendah mengikuti benturan pertama di jembatan.

### E09S02 — Belah Batu
- 00–10s | Gazan 「大剣・岩割り！」 / “Pedang Raksasa: Belah Batu!” Bilah menghantam lantai, retak batu dan dentum; Jin melompat ke sisi, Baro parry.
- 10–20s | Jin membalas cepat ke celah tangan, Gazan memutar greatsword. Baro (teriak) 「正面はだめだ！」 / “Jangan dari depan!”
- 20–30s | Jin menarik diri dari jangkauan, Baro menyapu bilah lawan ke arah kosong. Gazan memutar poros menuju panel, memblokir akses.

### E09S03 — Pintu di bawah
- 00–10s | Parallel cut L5: Goro dan Dargus menahan gerbang, bahu/pergelangan terluka; Sena memapah warga. Goro (terengah) 「あと何人だ！」 / “Masih berapa orang!”
- 10–20s | Lila (cemas) 「まだ十人以上が門の内側！」 / “Masih lebih dari sepuluh orang di sisi dalam gerbang!” Sena 「順番に！ 押さないで！」 / “Bergantian! Jangan dorong!”
- 20–30s | Gerbang menekan perisai, tidak runtuh. Cut L6: Baro mendengar gemuruh mesin, menatap Jin. Baro 「制御装置だ。あれを止めろ。」 / “Mesin kontrolnya. Hentikan itu.”

### E09S04 — Guntur Baja
- 00–10s | Jin mencoba lari memutar Gazan; Gazan 「鋼の雷！」 / “Guntur Baja!” Blok dan ayunan balasan berat, denting gunmetal; Jin menahan dengan katana.
- 10–20s | Baro 「隻眼・逆流！」 / “Mata Tunggal: Balik Arus!” Membelokkan greatsword tepat saat Jin menggeser posisi. Jin berlari ke panel.
- 20–30s | Gazan menarik pedang, menendang ruang antara mereka. Jin berhenti agar tidak mengenai Baro. Gazan memukul bilah cadangan sekali, muncul retak tipis, bentuk masih utuh; aura aktif.

### E09S05 — Napas yang patah
- 00–10s | Gazan menyerang balik dengan sisi greatsword, benturan mengenai rusuk kanan Jin melalui blok; Jin membentur pilar, sulit bernapas.
- 10–20s | Baro menahan Gazan. Baro (marah karena takut) 「こっちは任せろ、ジン！」 / “Serahkan bagian sini padaku, Jin!” Jin memegang rusuk, luka lain tidak berubah.
- 20–30s | Jin memaksa berdiri, menghunus katana cadangan dan merayap ke panel. Gazan mencoba mengejar tetapi Baro menutup celah dengan katana. Aura Jin OFF saat ia bekerja pada panel.

### E09S06 — Pengunci terakhir
- 00–10s | Jin memeriksa tanda biru pengunci jarak jauh pada pelat, mengingat diagram Lila; ia menemukan pengunci mekanisme. Jin (lirih) 「リラが言ってた印だ。」 / “Tanda yang disebut Lila.”
- 10–20s | Jin menggeser pengunci, mesin melemah. Gazan melihat panel mulai mati, berputar menyerang. Baro mendorong Jin dari jalur bilah dan menahan benturan, luka bahu kanan memburuk.
- 20–30s | Jin menarik pengunci biru hingga putus koneksi kendali jarak jauh secara permanen, panel biru padam. Tanda putih penyangga masih aktif, tidak harus dimatikan. Cut L5 gerbang berhenti turun. Baro berhadapan dengan Gazan, bukan mati dulu. 
   
### E09S07 — Hancurnya Benteng
- 00–10s | Gazan 「城塞崩し！」 / “Hancurnya Benteng!” Greatsword menekan kuat menuju Jin yang masih dekat panel. Baro menyambar garis serangan dan melindungi Jin dari benturan fatal.
- 10–20s | Baro menerima luka berat, tebasan tidak ditampilkan detail grafis; darah pada pakaian, ia terdorong. Jin (berteriak) 「バロ！」 / “Baro!”
- 20–30s | Jin menangkis lanjutan dengan katana cadangan, yang kini retak jelas. Gazan mundur sesaat karena mesin memercik dari benturan; Jin memapah Baro ke balik pilar yang aman. Aura Jin/Baro OFF saat mundur.

### E09S08 — Katana cadangan rusak
- 00–10s | Jin mengangkat bilah cadangan yang retak, melindungi Baro. Gazan menerjang, Jin blok dengan tubuh miring agar tidak menabrak Baro.
- 10–20s | Bilah cadangan patah oleh benturan, sebagian jatuh. Jin melempar gagang yang rusak ke lantai, menarik Baro menggunakan kedua tangan, berlindung di balik dinding mesin. Gazan mencari jalan memutar.
- 20–30s | Baro (lemah) 「装置は？」 / “Mesinnya?” Jin (panik) 「止めた！ しゃべるな！」 / “Sudah kuhentikan! Jangan bicara!” Baro tersenyum lega, napas pendek. Semua aura OFF di tempat berlindung.

### E09S09 — Mereka berhasil keluar
- 00–10s | Cut L5: kendali remote gerbang sudah putus permanen; Dargus dan Goro menggeser pengganjal. Tawanan melewati gerbang menuju lorong servis panjang; Sena menuntun, Lila menghitung.
- 10–20s | Sena (lega) 「開いた！ 進んで！」 / “Terbuka! Terus jalan!” Dargus menjaga barisan. Rombongan terakhir membawa tawanan yang terluka dengan tandu melewati jalan turun; belum semua mencapai ujung jalur.
- 20–30s | Cut L6: Jin menekan kain pada luka Baro, menangis tertahan. Jin 「もう大丈夫だ。帰ろう。」 / “Semuanya sudah aman. Ayo pulang.” Baro menggeleng pelan.

### E09S10 — Utang makan
- 00–10s | Baro memegang pergelangan Jin agar berhenti panik. Baro (lemah) 「ジン……許せとは言わない。」 / “Jin... aku tidak meminta kau memaafkanku.”
- 10–20s | Jin (suara pecah) 「馬鹿。まだ終わってない。」 / “Bodoh. Kita belum selesai.” Baro menahan senyum.
- 20–30s | Baro 「飯、まだ奢ってもらってないぞ。」 / “Kau belum mentraktirku makan.” Jin menahan tangis dan mengguncang kepala, mencoba menahan luka, tidak ada musik besar.

### E09S11 — Perpisahan Baro
- 00–10s | Jin (menangis) 「じゃあ起きろよ！ 今、奢るから！」 / “Kalau begitu bangun! Akan kutraktir sekarang!” Baro menggerakkan tangan ke katana tua yang utuh, menyodorkannya.
- 10–20s | Baro (bisik) 「……また今度な。」 / “...Lain kali saja.” Tangan Baro lemas, napas berhenti. Jin memegangi tangannya, diam. Fiksasi wajah, tidak ada aura.
- 20–30s | Jin menaruh kain di tubuh Baro, mengambil katana tua Baro utuh, sarung khas, menyisakan katana cadangan rusak di lantai; pecahan Rai masih tersimpan. Musik satu nada rendah lalu hening.

### E09S12 — Amarah mulai menyala
- 00–10s | Jin bangkit, air mata dan darah lama di pipi kanan, semua perban dan robekan tetap. Gazan muncul dari balik mesin, mengangkat greatsword.
- 10–20s | Gazan (menghina) 「無駄死にだな。」 / “Dia mati sia-sia.” Jin (suara rendah, gemetar) 「……黙れ。」 / “...Diam.”
- 20–30s | Gazan mengayun, Jin menghunus katana Baro dan menangkis. Aura hitam-abu ON baru ketika duel dimulai, intens tetapi bilah normal, belum ada Dewa Neraka. Close-up mata Jin yang marah, percik mengisi akhir. Overlay TO BE CONTINUED 27–30s.

# EPISODE 10 — Amarah yang Menelan Jiwa
L6 lanjutan. Jin memakai katana Baro utuh; semua luka/balutan termasuk rusuk kanan menetap. Musik original agresif, terputus saat Jin sadar. Dewa Neraka hanya debut saat Jin mengendalikan amarah, bukan ketika mengamuk tanpa arah.

### E10S01 — Aku akan membunuhmu
- 00–10s | Start dari benturan terakhir. Jin mendorong greatsword Gazan dan menyerang tanpa pola; kamera tracking agresif namun jelas. Aura hitam-abu menggila, katana tetap normal.
- 10–20s | Jin (amarah) 「許さない！」 / “Aku tidak akan memaafkanmu!” Gazan menangkis, luka ringan lengannya dari tebasan Jin. Gazan (tertawa) 「そうだ、来い！」 / “Ya, ayo!”
- 20–30s | Jin menendang greatsword dan mengayun lagi, recoil mengenai tiang mesin dekat jalur kabel. SFX alarm mulai berdenting, Jin mengabaikan. Baro tidak muncul hidup.

### E10S02 — Gerbang nyaris runtuh
- 00–10s | Gazan menarik Jin ke area mekanisme; Jin menepis serangan dan menebas terlalu dekat penyangga keselamatan bertanda putih, terpisah dari remote biru yang telah putus. Pecahan mesin fantasi jatuh, alarm keras.
- 10–20s | Jin (marah pada Gazan) 「逃がすか！」 / “Takkan kubiarkan kau kabur!” Ia memburu Gazan tanpa melihat indikator penyangga keselamatan putih berkedip merah karena getaran fisik, bukan remote aktif lagi.
- 20–30s | Cut L5: gerbang tetap terbuka tetapi penyangga di jalur servis bergetar, tandu rombongan terluka harus berhenti. Dargus menahan pintu, Goro mendongak. Goro 「またかよ！」 / “Lagi?!” Sena mengarahkan warga menjauh dari bagian yang berguncang.

### E10S03 — Suara mereka
- 00–10s | Lila membuka saluran komunikasi mekanis lama antar lantai (tabung gema yang tampak sejak panel L5), bukan panggilan ajaib. Lila (teriak) 「ジン！ 支えが壊れかけてる！」 / “Jin! Penyangganya hampir hancur!”
- 10–20s | Cut L6: suara Lila terdengar lewat tabung di dinding, Jin masih menyerang. Sena (off via tabung) 「まだ中に人がいる！」 / “Masih ada orang di dalam!”
- 20–30s | Jin tersentak, hampir menerima serangan Gazan, menahan katana dan mundur. Gazan tertawa rendah. Jin melihat lampu merah dan getaran; amarahnya mulai berubah takut.

### E10S04 — Siapa yang kau lindungi?
- 00–10s | Jin melangkah mundur ke ceruk, duel jeda, aura OFF. Ia melihat ujung syal merah, darah di tangan, dan katana Baro.
- 10–20s | Ingatan visual bisu 2–3 detik: Mira mengikat syal, Rai memperagakan langkah, Baro menyerahkan air/perban. Tidak salin audio/voice line lama. Jin (bisik saat ini) 「俺は……何をしてるんだ。」 / “Aku... sedang melakukan apa?”
- 20–30s | Gazan mengangkat greatsword di ujung lorong. Jin melihat panel keselamatan dan jalur alternatif. Ia tidak menyerang; memutuskan mengamankan mekanisme lebih dulu.

### E10S05 — Kesempatan untuk membalas
- 00–10s | Gazan membuka celah saat mengejar, Jin bisa menyerang tetapi melihat baut mekanisme mulai lepas. Gazan (mengejek) 「どうした、復讐は？」 / “Kenapa? Mana balas dendammu?”
- 10–20s | Jin mundur dan menahan penyangga panel keselamatan, menggunakan tangan kanan; rusuk kanan sakit. Jin (pada dirinya) 「もう誰も失わない。」 / “Aku tak akan kehilangan orang lagi.”
- 20–30s | Gazan mencoba menerjang, Jin blok satu kali dengan katana Baro, lalu mengamankan penyangga secara mekanis di tanda putih sesuai diagram Lila; remote biru tetap mati. Alarm mereda; aura aktif hanya saat blok, OFF setelah ia kembali bekerja.

### E10S06 — Mereka dulu
- 00–10s | Cut L5: penyangga stabil, gerbang tetap terbuka; Lila melihat indikator putih kembali menyala stabil. Lila (lega) 「大丈夫、開いたまま！」 / “Aman, pintunya tetap terbuka!”
- 10–20s | Sena menuntun rombongan tandu melanjutkan perjalanan turun; sebagian warga telah mencapai luar. Sena (via tabung) 「ジン、ありがとう！」 / “Jin, terima kasih!” Goro dan Dargus tetap menahan rombongan terakhir.
- 20–30s | Cut L6: Jin melepas tangan dari panel, menarik napas. Jin (lebih tenang) 「今度こそ、守る。」 / “Kali ini, aku akan melindungi mereka.” Ia menghunus katana Baro, berbalik menghadapi Gazan.

### E10S07 — Tatapan yang berbeda
- 00–10s | Jin berjalan ke tengah lantai aman jauh dari panel. Gazan 「やっと来たか。」 / “Akhirnya kau datang.” Jin (tenang) 「ここから先には行かせない。」 / “Aku tidak akan membiarkanmu melewati sini.”
- 10–20s | Gazan mengayun greatsword, Jin menghindar dan parry hemat, aura hitam-abu menjadi terkendali, tidak api. Kamera tracking kaki stabil.
- 20–30s | Jin mengalihkan serangan lawan ke area kosong, melakukan counter tepat yang menyayat sisi mantel/lengan Gazan; luka menetap. Gazan memutar bilah, rahang terkatup.

### E10S08 — Pengendalian
- 00–10s | Gazan menggunakan pola serangan biasa yang berat, Jin menangkis dua kali dan berputar melewati sisi, tidak menghantam struktur.
- 10–20s | Gazan (kecewa) 「怒れよ！ 殺したいんだろ！」 / “Marahlah! Kau ingin membunuhku, kan!” Jin (terkontrol) 「もう復讐のためには戦わない。」 / “Aku tidak lagi bertarung demi balas dendam.”
- 20–30s | Jin menurunkan bahu, mengatur napas, mengubah ritme ke langkah kedua. Bilah normal hingga E10S09; aura hitam-abu intens terkontrol. Gazan mengayun.

### E10S09 — Dewa Neraka
- 00–10s | Jin berputar menahan greatsword lewat parry bertingkat. Kamera tetap cukup wide untuk melihat dua bilah; luka pada rusuk membuatnya meringis.
- 10–20s | Jin 「黄昏の斬撃、第二歩、地獄神！」 / “Tebasan Senja.. Langkah Kedua : Dewa Neraka!” Katana Baro diselimuti API BIRU. Parry, tebas balik horizontal dan hantam vertikal terarah pada bilah lawan; percik api biru, greatsword terpental, luka Gazan jelas.
- 20–30s | Api OFF. Jin terengah hebat, tidak kebal; Gazan goyah dan mencoba meraih greatsword. Jin menahan rusuk, mengangkat pedang normal sekali lagi, kamera jeda singkat.

### E10S10 — Pertarungan selesai
- 00–10s | Gazan menarik greatsword kembali dan melakukan serangan putus asa. Jin menggeser kaki, menepis bilah ke lantai kosong.
- 10–20s | Jin menyelesaikan satu tebasan biasa ke siluet tubuh Gazan, impact jelas tanpa close-up gore. Gazan roboh, aura OFF. Bilah Baro tetap utuh, api OFF.
- 20–30s | Jin berdiri terengah, menurunkan katana, aura OFF. Jin (lirih, menunduk) 「終わったよ、バロ。」 / “Sudah berakhir, Baro.” Ia tidak merayakan. Mesin L6 padam terkendali, pintu L7 terbuka.

### E10S11 — Yang ditinggalkan
- 00–10s | Jin kembali ke tempat Baro, menutup tubuhnya dengan kain dan merapikan kain, menyimpan sarung katana Baro utuh. Gagang/bilah katana cadangan rusak tetap tertinggal di lantai ruang mesin. Wajah Jin basah.
- 10–20s | Sena (via tabung, lega berat) 「最後の担架が、出口に近づいてる。」 / “Tandu terakhir sudah mendekati pintu keluar.” Jin 「バロが……助けてくれた。」 / “Baro... yang menyelamatkan mereka.”
- 20–30s | Hening. Sena (suara serak) 「そう……。忘れないよ。」 / “Begitu... Kita takkan melupakannya.” Jin bangkit, menyimpan pecahan Rai aman, menatap tangga atas.

### E10S12 — Orang yang ditunggu
- 00–10s | Jin menaiki tangga L7 perlahan karena cedera, langit prafajar melalui bukaan. Kamera mendekat katana Baro utuh, aura OFF.
- 10–20s | Pintu terakhir terbuka. Vorgan berdiri di depan singgasana dan inti yang berdenyut. Vorgan (tenang) 「その目、昔の私と同じだ。」 / “Tatapan itu sama seperti tatapanku dulu.”
- 20–30s | Jin (dingin) 「家族を殺したのは、お前だ。」 / “Kaulah yang membunuh keluargaku.” Vorgan 「そしてお前は、私になる。」 / “Dan kau akan menjadi sepertiku.” Jin berhenti, tangan pada gagang. Overlay TO BE CONTINUED 27–30s.

# EPISODE 11 — Penguasa Menara
L7: ruang singgasana hitam dengan konsol inti, saluran energi dari bawah, lantai luas, bukaan langit masuk cahaya prafajar. Musik original motif Vorgan rendah, duel katana intens. Tidak ada jurus tiruan Jin milik Vorgan; kesamaan fundamental footwork berasal dari masa lalu Rai/Vorgan.

### E11S01 — Di depan penguasa
- 00–10s | Jin berdiri di ambang, melihat inti berdenyut melewati singgasana. Vorgan tidak menyerang dulu, aura OFF. Jin 「何のために、あんなことをした。」 / “Untuk apa kau melakukan semua itu?”
- 10–20s | Vorgan (kalem) 「この塔で国を守る。」 / “Dengan menara ini, aku akan melindungi negeri.” Jin (geram) 「あの人たちの命で？」 / “Dengan nyawa orang-orang itu?”
- 20–30s | Vorgan menunjuk inti, dinding relief menampilkan benteng lama; tidak ada layar modern atau teknologi baru yang tidak disepakati. Vorgan 「もう、守れずに失うのはごめんだ。」 / “Aku tidak mau kehilangan siapa pun lagi karena gagal melindungi mereka.” Jin melihat dengan jijik.

### E11S02 — Orang yang pernah kalah
- 00–10s | Ingatan visual singkat Vorgan: benteng lampau hancur, Vorgan berlutut di dekat tangan tertutup kain; tidak ada nama baru, tidak mengangkat korban lama hidup. Vorgan (narasi dari masa kini) 「かつて、私の故郷は焼かれた。」 / “Dulu, kampung halamanku dibakar.”
- 10–20s | Kembali Vorgan dan Jin di ruang inti. Vorgan 「力がなければ、何一つ守れない。」 / “Tanpa kekuatan, tak satu pun bisa dilindungi.” Jin (pahit) 「だから他人を犠牲にするのか。」 / “Jadi kau mengorbankan orang lain?”
- 20–30s | Vorgan menatap Jin tanpa menyesal. Vorgan 「少数で済むなら、その方がいい。」 / “Kalau cukup dengan sedikit korban, itu lebih baik.” Jin mengeratkan gagang katana Baro.

### E11S03 — Ayahku berbeda
- 00–10s | Jin menunjukkan surat/pecahan Rai yang terbungkus, tidak menyerahkan. Jin 「父さんは、塔を止めた。」 / “Ayahku menghentikan menara.”
- 10–20s | Vorgan 「あいつは弱さを選んだ。」 / “Dia memilih kelemahan.” Jin (tegas) 「違う。人を選んだんだ。」 / “Bukan. Dia memilih manusia.”
- 20–30s | Vorgan menghunus katana ungu-hitam, Jin menghunus katana tua Baro. Vorgan 「なら、証明してみろ。」 / “Kalau begitu, buktikan.” Aura mulai ON saat keduanya memasang kuda-kuda duel di akhir.

### E11S04 — Titah Kegelapan
- 00–10s | Vorgan 「闇の勅命！」 / “Titah Kegelapan!” Ayunan berat terarah ungu, Jin menangkis dua benturan, rusuk sakit. Kamera low tracking mengelilingi mereka.
- 10–20s | Jin mencoba membalas dua tebas, Vorgan membaca langkah dan menepis mudah, memutar pinggul serta kaki seperti pola dasar Rai.
- 20–30s | Jin terdorong beberapa langkah, menahan napas. Vorgan (menilai) 「まだ足が浮いている。」 / “Pijakanmu masih tidak mantap.” Jin terkejut oleh kemiripan nasihat ayahnya.

### E11S05 — Bulan melawan bayang
- 00–10s | Jin mengatur langkah, menerjang ketika Vorgan memutar bilah. Vorgan menunggu.
- 10–20s | Jin 「黄昏の斬撃、第一歩、満月！」 / “Tebasan Senja.. Langkah Pertama : Bulan Purnama!” API MERAH melingkar, Vorgan parry presisi dari sisi, tidak meniru api serangan; mantel ungu tersayat ringan.
- 20–30s | Api OFF, Jin terengah; Vorgan maju tanpa ragu, luka dangkal pada lengan Vorgan tetap terlihat. Vorgan 「ライの癖が残っている。」 / “Kebiasaan Rai masih terlihat.” Jin menatapnya marah, bertahan.

### E11S06 — Rantai Bayang Takhta
- 00–10s | Vorgan 「王座の影鎖！」 / “Rantai Bayang Takhta!” Rangkaian parry dan counter dengan afterimage ungu berlapis, bukan rantai fisik. Jin menahan satu, dua, mundur.
- 10–20s | Balasan Vorgan menyayat pinggang kiri Jin, mantel robek baru, darah stylized. Jin (menahan sakit) 「ぐっ……！」 / “Ghh...!” Lutut goyah.
- 20–30s | Jin menggunakan katana Baro menopang posisi tanpa membuatnya patah, menghindar serangan lanjutan dengan langkah pendek. Vorgan menunggu di arena, aura aktif selama kuda-kuda duel.

### E11S07 — Satu guru, dua jalan
- 00–10s | Jin melihat langkah kaki Vorgan dan mengingat posisi Rai di halaman (insert bisu <2 detik). Jin 「父さんと同じ動きだ。」 / “Gerakanmu sama seperti Ayah.”
- 10–20s | Vorgan (tenang) 「共に剣を学んだ。それだけだ。」 / “Kami pernah mempelajari pedang bersama. Itu saja.” Jin memegang kuat katana.
- 20–30s | Vorgan 「あいつは、勝てる時に剣を置いた。」 / “Dia meletakkan pedang saat sebenarnya bisa menang.” Jin menahan serangan berikut, percikan menyala, tidak ada salinan teknik.

### E11S08 — Dewa Neraka melawan penguasa
- 00–10s | Vorgan menekan dengan serangan berat; Jin menarik garis pertarungan menjauh dari konsol, lalu parry.
- 10–20s | Jin 「黄昏の斬撃、第二歩、地獄神！」 / “Tebasan Senja.. Langkah Kedua : Dewa Neraka!” API BIRU, rangkaian tebas cepat + impact vertikal; Vorgan menahan dua, ketiga menyayat bahu kiri Vorgan. 
- 20–30s | Api OFF, Jin kehabisan napas, terdorong ke tepi arena, rasa sakit rusuk dan pinggang. Vorgan mundur sejenak, darah di bahu kiri, menatap Jin serius. Tidak ada pemulihan mendadak.

### E11S09 — Putusan Sang Penguasa
- 00–10s | Vorgan 「覇者の裁き！」 / “Putusan Sang Penguasa!” Gerak katana tinggi-tekanan dengan lintasan ungu kehitaman, benturan kuat. Jin menahan satu ayun sambil terseret.
- 10–20s | Jin memiringkan tubuh menghindari tebasan berikutnya; serangan Vorgan menghantam bagian pelindung konsol inti. Percikan, pelat kendali retak dan denyut energi membesar.
- 20–30s | Lampu arena berkedip, cadangan energi lama pada inti mengeluarkan gelombang cahaya lingkungan yang mengguncang struktur ujung terowongan; belum ada penarikan nyawa massal; Vorgan berdiri lagi di dekat singgasana, Jin melihat konsol. Aura tetap ON hanya selama keduanya masih siap menyerang.

### E11S10 — Yang tertinggal di bawah
- 00–10s | Cut pos dekat ujung luar jalur servis, bukan kembali ke gerbang L5: tandu terakhir hampir sampai di luar ketika terowongan di dekat mulut goa berguncang oleh lonjakan inti. Gerbang L5 tetap terbuka. Lila menggunakan tabung komunikasi pos keluar; rombongan pertama telah aman.
- 10–20s | Lila (via tabung, panik) 「核が暴走してる！ 道が崩れる！」 / “Intinya lepas kendali! Lorongnya bisa runtuh!” Sena 「あと少しだから、急いで！」 / “Tinggal sedikit, cepat!”
- 20–30s | Cut L7: Jin mendengar peringatan lewat tabung. Ia melihat inti dan panel kendali. Jin (gentar) 「……まずい。」 / “...Gawat.” Vorgan masih tertatih, katana tergenggam.

### E11S11 — Pilihan yang nyata
- 00–10s | Vorgan maju mengayun, Jin menahan dan menepis katana, Vorgan kehilangan keseimbangan. Jin memiliki celah serangan penentu.
- 10–20s | Lila membaca diagram di pos luar (via tabung) 「七階の停止盤！ 赤い印を合わせて！」 / “Panel penghenti lantai tujuh! Sejajarkan tanda merah!” Kamera memperlihatkan panel beberapa langkah di sisi lain.
- 20–30s | Jin mengangkat katana ke Vorgan lalu membeku menatap inti; ia tahu tak cukup waktu melakukan keduanya dengan aman. Vorgan mengangkat wajah, darah bahu, tersenyum getir.

### E11S12 — Pilih
- 00–10s | Vorgan tidak segera menyerang, aura OFF sesaat karena jeda duel. Vorgan (rendah) 「私を殺しに来たんだろう。」 / “Kau datang untuk membunuhku, bukan?”
- 10–20s | Suara mekanisme runtuh dari bawah; Jin memegang katana Baro, tubuh gemetar, melihat panel, lalu Vorgan.
- 20–30s | Vorgan (dingin) 「選べ、ジン。」 / “Pilih, Jin.” Jin menarik napas; ujung pedang perlahan mengarah turun. Cut di gerakan itu sebelum keputusan jelas. Overlay TO BE CONTINUED 27–30s.

# EPISODE 12 — Janji yang Akhirnya Ditepati
L7 sampai desa. Musik original finale: mula-mula ketegangan, duel, lalu hening dan motif keluarga kembali sebagai aransemen baru. Tidak ada reset luka atau resurrection. Final boss Vorgan mati, inti padam, para tawanan selamat, kisah arc ditutup.

### E12S01 — Pilih yang masih hidup
- 00–10s | Start dari Jin menurunkan pedang. Ia melihat Vorgan dapat diserang, namun mengalihkan pandangan ke panel inti yang berkedip. Jin (tenang) 「あんたを倒すより、大事なことがある。」 / “Ada yang lebih penting daripada mengalahkanmu.”
- 10–20s | Jin berlari pincang ke konsol, menyarungkan katana Baro agar tangan bebas. Vorgan (terkejut/tersinggung) 「……何？」 / “...Apa?”
- 20–30s | Jin memegang panel dengan tangan kanan. Jin 「助けを待ってる人がいる。」 / “Ada orang yang menunggu untuk diselamatkan.” Aura OFF saat tidak berduel. Inti bergetar.

### E12S02 — Kata-kata Lila
- 00–10s | Jin melihat tanda merah pada pelat fantasi, menahan rasa sakit, mengatur posisi sesuai arahan Lila. Jin (ke tabung) 「赤い印、見えた！」 / “Tanda merahnya terlihat!”
- 10–20s | Lila (via tabung) 「二つを合わせたら、停止できる！」 / “Sejajarkan keduanya, lalu bisa dihentikan!” Jin menggeser pelat, mekanisme melawan; tekanan baterai melemah.
- 20–30s | Vorgan bangkit, melangkah mendekat dengan katana, luka bahu tetap. Vorgan (marah) 「触るな！」 / “Jangan sentuh!” Jin menyelesaikan pergeseran dan menghindar dari ayunan pertama tanpa mengulang seluruh aksi.

### E12S03 — Mereka keluar
- 00–10s | Inti padam bertahap sebelum fajar; getaran berhenti dan terowongan keluar stabil. Jin memastikan panel mati, aura OFF saat selesai, tidak meledak besar atau membawa kematian tanpa alasan.
- 10–20s | Cut mulut terowongan di kaki menara: tandu dan warga terakhir keluar dipandu Sena, Lila, Goro, Dargus dan Orvak yang berjaga di luar. Sena (lega) 「全員、出た！」 / “Semuanya sudah keluar!” Lila tetap di pos tabung dekat mulut terowongan yang kini aman untuk memberi kabar.
- 20–30s | Cut L7: Jin mendengar kabar, tersenyum pendek. Vorgan menyerang dari sisi; Jin kembali menghunus katana Baro dan menangkis. Aura hitam-abu serta ungu ON kembali.

### E12S04 — Pertarungan terakhir
- 00–10s | Vorgan (murka) 「私の築いたものを、壊したな！」 / “Kau menghancurkan semua yang kubangun!” Ayunan katana agresif, tidak memakai jurus tiruan.
- 10–20s | Jin menangkis dua kali, mundur dengan pinggang/luka rusuk masih sakit. Jin 「人の命は、あんたのものじゃない！」 / “Nyawa manusia bukan milikmu!”
- 20–30s | Vorgan berteriak dan menyerang lebih cepat, Jin menghindar lalu parry; kamera whip-pan mengikuti bilah, debu dan darah lama tetap. Kedua pedang tidak berubah bentuk.

### E12S05 — Warisan yang sesungguhnya
- 00–10s | Jin nyaris jatuh dalam posisi mirip latihan E01. Ia melihat genggaman katana Baro, bagian pecahan Rai di pinggang, syal merah. Napas terputus.
- 10–20s | Vorgan menerjang; Jin tidak membalas dengan amarah, mengendurkan bahu dan menggeser kaki seperti latihan. Cut bisu singkat Rai di halaman dan diagram garis tunggal pada panduan, kembali duel sekarang.
- 20–30s | Jin (tenang, tajam) 「……もう迷わない。」 / “...Aku tidak akan ragu lagi.” Ia menahan katana lawan sesaat, menciptakan ruang, api belum menyala. Vorgan memutar untuk serangan akhir.

### E12S06 — Pembelah Dimensi
- 00–10s | Vorgan mengangkat katana dan menerjang. Jin menempatkan kaki tepat, luka pinggang tetap menetes, udara seolah hening saat menarik napas. Kamera dari wide duel ke bilah.
- 10–20s | Jin (seruan jelas sekali) 「黄昏の斬撃、第三歩、次元を裂く刃！」 / “Tebasan Senja.. Langkah Ketiga : Pembelah Dimensi!” Katana Baro menyala API HITAM dengan tepi abu tipis; satu tebasan terarah. Retak ruang sesaat tepat sepanjang lintasan, menembus pertahanan Vorgan, siluet tebasan tubuh penentu tanpa close-up gore.
- 20–30s | Dentang dan retak sesaat selesai; retakan menutup, api hitam OFF, bentuk katana tetap utuh. Vorgan jatuh dengan luka fatal, aura OFF. Jin jatuh satu lutut akibat hampir habis stamina, aura OFF karena duel berakhir. Hening.

### E12S07 — Kekalahan Vorgan
- 00–10s | Vorgan tergeletak dengan luka fatal; Jin menahan dirinya di lantai. Vorgan (sangat lemah) 「なぜ……私を後回しにした。」 / “Kenapa... kau tidak menghabisiku lebih dulu?”
- 10–20s | Jin (napas berat, tidak triumfal) 「生きている人がいたからだ。」 / “Karena ada orang-orang yang masih hidup.” Vorgan menatap inti yang padam; ekspresinya berubah menjadi getir, tidak meminta ampun.
- 20–30s | Vorgan 「……そうか。」 / “...Begitu.” Napasnya berhenti. Katana Vorgan terlepas. Jin menunduk, bukan merayakan. Tidak ada aura, tidak ada hidup kembali. 
   
### E12S08 — Menara diam
- 00–10s | Jin menekan luka pinggang, menyarungkan katana Baro dengan susah payah. Konsol dan inti mati total. Cahaya pagi mulai masuk, menara tetap berdiri tidak aktif.
- 10–20s | Lila (via tabung, lega) 「塔が静かになった……！」 / “Menaranya telah tenang...!” Jin (lelah, lirih) 「終わった。」 / “Sudah berakhir.”
- 20–30s | Jin berjalan perlahan menuju tangga, mengambil napas setiap langkah, tidak teleport. Cut editorial jelas dari L7 ke bagian bawah tangga L6 pada akhir, menunjukkan perjalanan turun beberapa menit.

### E12S09 — Membawa pulang Baro
- 00–10s | L6, Jin duduk dekat kain yang menutupi Baro. Sena dan Goro kembali melalui tangga servis untuk menjemput mereka, Lila membawa perban; Orvak menjaga pintu keluar dan warga, Dargus bersama penjaga yang menyerah menjemput para penjaga lantai yang sebelumnya dilucuti/ditahan. Sena (pelan) 「ジン……。」 / “Jin...”
- 10–20s | Jin (patah suara) 「バロを、連れて帰りたい。」 / “Aku ingin membawa Baro pulang.” Goro (mantap) 「あたりめえだ。」 / “Tentu saja.”
- 20–30s | Goro bersama Sena mengangkat jenazah tertutup kain ke tandu sederhana dari sisa papan; Lila membantu balut pinggang kiri Jin, perban lama/luka lain tetap. Cut editorial ke luar gerbang dengan kelompok membawa Baro, cahaya pagi.

### E12S10 — Pulang bukan berarti semuanya kembali
- 00–10s | Di desa, beberapa warga selamat merawat korban dan menyimpan makanan; sisa pasukan KARA yang menyerah dibawa ke penjagaan oleh Dargus dan warga, termasuk Zarek, Brakka, Kairn dan Zerath yang sebelumnya dilucuti (semua hidup dan dirawat sesuai luka masing-masing). Tidak ada fight. Jin berjalan bersama kelompok.
- 10–20s | Di lokasi keluarga yang sudah tertutup kain, kelompok memberi penghormatan. Cut waktu singkat beberapa jam ke tiga makam sederhana Rai, Mira, Baro. Tidak menampilkan jasad. Jin meletakkan bunga dan makanan kecil di depan makam.
- 20–30s | Jin (berbisik ke makam Baro) 「飯、約束だったな。」 / “Soal traktir makan, itu janji kita, ya.” Ia menaruh sepotong roti, menahan air mata. Sena berdiri jauh, tidak mengganggu.

### E12S11 — Gerakan yang akhirnya benar
- 00–10s | Siang hangat, setelah perawatan. Halaman latihan lama rusak tetapi tiang yang penuh bekas masih berdiri. Semua perban/luka kering dan robekan tetap. Jin mencabut kayu sederhana dari puing aman, bukan pedang Rai yang kembali utuh.
- 10–20s | Jin mengulangi gerakan kecil E01 dengan kayu tanpa aura/jurus; pijakan stabil, bahu rileks. Ia berhenti setelah satu ayunan, teringat Rai tertawa di E01 dalam insert bisu sesaat.
- 20–30s | Jin menatap tiang, tersenyum pahit, meletakkan kayu. Jin (pelan) 「できたよ、父さん。」 / “Aku berhasil, Ayah.” Sena memanggil dari belakang; Jin berbalik.

### E12S12 — Makan bersama
- 00–10s | Meja sederhana di luar rumah yang rusak. Sena, Goro, Lila, dan Jin duduk. Lila menaruh mangkuk tambahan untuk mengenang Baro. Goro (hangat, berusaha bercanda) 「冷める前に食えよ。」 / “Makanlah sebelum dingin.”
- 10–20s | Jin melihat mangkuk kosong, mengenang tiga mangkuk keluarga, lalu memandang teman-temannya. Sena (lembut) 「いただこう。」 / “Ayo makan.” Jin (tersenyum sambil berkaca-kaca) 「……うん。」 / “...Iya.”
- 20–30s | Jin melihat langit terang dan makam dari jauh. Jin (lirih) 「父さん、母さん……やっとわかったよ。」 / “Ayah, Ibu... akhirnya aku mengerti.” Kamera crane pelan menjauh dari meja dan menara yang kini sunyi, syal merah berkibar. Overlay THE FLOOR — END OF ARC I 27–30s. Musik original motif keluarga menutup, tidak menuju arc lain secara paksa.

---

# Audit produksi dan story bible ringkas
- 12 episode; 12 scene per episode; tiga jendela waktu per scene (00–10/10–20/20–30); 30 detik × 144 = 4320 detik = 72 menit cerita. Opening tetap 90 detik, ditempatkan setelah S01 sebelum S02 E01–E12, bukan bagian kuota cerita. 12 × 7:30 = 90 menit total tayang; 3 klip opening dibuat sekali dan dipakai ulang. 147 klip unik.
- Misteri terencana: lambang di E01S01 + Vorgan menyapa Rai E01S11 → segel E02S10 → bukti arsip E06S11–12 dan E07S05/09. Baro kenal pedang E03S12 + tuduhan E04S12 → pengakuan E05S12/E06S01–02 → penyelamatan E06/E09. Janji makan E01S05–06 → duka E02S09 → janji Jin-Baro E04S11 → kematian E09S10–11 → penghormatan E12S10–12. Tujuan tawanan E03S02/E07S11–12 → evakuasi E08–12. Masa lalu Vorgan E01S12/E07S10 → alasan E11S01–03. Jin memilih pihak hidup E02S11–12/E03S07/E08S05 → ujian E10S04–06/E11S12 → jawaban E12S01–03.
- Alur waktu: E01 pagi hingga petang; E02 malam; E03–E09 malam sebelum fajar, potongan waktu seperlunya; E10–E12S08 menjelang fajar hingga pagi; E12S09–12 beberapa jam setelah kejadian (cut editorial jelas). Tidak menunda waktu dengan adegan pengulangan.
- Tiga jurus Jin: debut MERAH E04S09, penggunaan berikut E05S09 dan E07S08/E11S05; BIRU E10S09 dan E11S08; HITAM hanya E12S06. Jurus dikenali lewat seruan Jepang tetap, subtitle exact dan visual api yang berbeda. Aura tubuh terpisah, fight-only, tidak ada jurus lama.
- Konsekuensi jatuh tempo: Rakan mati di E03S10, Brakka ditahan E04S10, Kairn ditahan E05S10, Zerath dilucuti/diamankan E07S08–10, Dargus membuka evakuasi E08S08–09, Gazan mati E10S10, Vorgan mati E12S07. Korban dan tahanan yang selamat dirawat/diamankan di luar pada E12S10. Rai/Mira meninggal E02, Baro E09.
- Cakupan akhir: ancaman inti ditutup, evakuasi selesai, final boss mati, perkembangan emosi selesai tanpa cliffhanger palsu. Arc 2 tidak ditetapkan.
- Bahasa: JP dan subtitle ID disusun khusus setiap scene; cue nama skill dan overlay bukan tambahan dialog. Waktu pengucapan belum diverifikasi dengan voice synthesis atau penutur manusia; uji timing tiap scene sebelum render agar tidak boros kuota. QC visual sesudah generate tetap wajib. Tidak ada video/audio yang dihasilkan dari dokumen ini.
- Audit V1.2: penjelasan geografi plaza/rumah, alasan Orvak, Baro mengenal lokasi desa, alasan Vorgan meninggalkan Rai, akses L1–L7, penyebab tiga ancaman evakuasi yang berbeda, indikator kontrol dan tabung komunikasi, serta nasib penjaga yang selamat diperjelas. Geometri dan kondisi katana tetap terpisah (kayu → Rai utuh → Rai patah disimpan → cadangan → cadangan patah → Baro utuh). Perubahan dialog terlokalisasi untuk ketepatan nuansa Jepang/Indonesia dan sebab-akibat; seluruh jurus tetap tiga, warna dan tempat debut tidak berubah.
- Status: DRAFT REVIEW, tidak mengubah repository GitHub ataupun status LOCKED produksi lama. Lulus audit internal naskah; belum berarti master/skill/asset repository sudah kompatibel. Setelah persetujuan cerita, sinkronkan semua dokumen resmi: jumlah lantai/episode, 3 jurus, jadwal debut, aturan opening/cold open, durasi tayang vs cerita, nama/floor villain, injury/weapon ledger, checkpoint baru dan lore. Character sheet lama dengan Gazan L10 wajib crop label/do not use old labels. Arsip naskah lama dan klip lama tetap sebagai versi terpisah, tidak dihapus atau digenerate ulang otomatis. Jangan campur instruksi lama dan baru untuk target sama. Uji baca/audio Jepang dan frame continuity pada tiap take sebelum LOCKED; kualitas suara, timing aktual dan animasi belum diverifikasi.

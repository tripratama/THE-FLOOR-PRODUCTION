## Latest owner-supplied official assets
- **VILLAIN_REFERENCE_FLOOR_06-10.webp** — latest user-provided villain sheet: Veyk (6), Mordak (7), Nox (8), Sylvara and Silas (9), Gazan (10). The existing JPG is a compatibility copy; prefer the new WEBP when supported, not a competing design.
- **FAMILY_REFERENCE_RAI_MIRA.webp** — latest user-provided Rai (Jin's father) and Mira (Jin's mother) sheet. Existing JPG remains a compatibility copy.
- **TITLE_EPISODE_01_MALAM_DESA_TERBAKAR.webp** — official user-provided Episode 1 title card. For editing/overlay only, use the Episode 1 text only in Episode 1. Keep LOGO_THE_FLOOR.png as the generic logo for other episodes. Do not bind the title artwork as a character or continuity reference.

All three new WebP files are unmodified. Existing images and canon remain unchanged; active Master 18.1.1 and Skill 4.6.2 update the production method.

---

# PUBLIC EDITION NOTE (repository only)
The two third-party study image files COMBAT_REFERENCE_STUDY_ONLY.jpg and BATTLE_SKILL_REFERENCE_STUDY_ONLY.jpg are not redistributed here. Use the corresponding .md text-only cue files in this public pack instead. The following guide includes the latest workflow; mentions of those JPG files refer to the owner’s private/local study materials, not files to fetch from this public repository. Do not request those JPEGs for public-mode production. Other nine image assets are unchanged. Repository folders supersede ZIP placement only, not Master/Skill production rules.

---

# THE FLOOR — VISUAL REFERENCE PACK v1
Untuk Master Produksi Terpadu Revisi 18.1.1 + Skill Video Production 4.6.2
29 Desember 2026

## Tujuan
Pindah akun Muse tanpa upload ulang MP4 referensi, memakai gambar permanen + PNG frame terakhir + ledger scene. Ini paket referensi visual, bukan video baru, bukan model, bukan pengganti generator Muse. Tidak ada audio atau video di ZIP ini. Ekstrak ZIP terlebih dahulu; pilih gambar yang relevan. Simpan sumber video asli utuh di arsip sendiri.

**PORTABLE_IMAGE_MODE default.** Target 1 klip standalone tepat 30 detik, 16:9 (target 1920×1080), tanpa extension/previous_video, tanpa split, retry otomatis, atau buka scene LOCKED. 12 scene = 360 detik; opening terpisah 3 × 30 = 90 detik. Dialog baru Jepang + subtitle Indonesia sesuai naskah target saja. FULL VIDEO REFERENCE LOCK tetap wajib pada setiap video yang benar-benar digunakan dalam VIDEO_REFERENCE_MODE pilihan eksplisit pengguna: utuh, zero audio dan zero subtitle stream terpisah, no trim.
 
## Metode terbaru (E03S05, berhasil menurut laporan pemilik)
- Ambil PNG akhir aktual, crop Jin full-body, crop pembanding Jin–Baro jika hadir, crop villain relevan, still grafik Scene 6. Anchor standoff hanya bila tersedia/approved atau komposit crop resmi tanpa stretch; tidak mengganti start frame, tidak perlu paksa generate gambar tambahan. Prioritaskan sesuai slot nyata.
- Dewasa dan ramping: contoh Jin 175 cm vs Kairn 190 cm → ~92% tinggi pada plane/perspektif sama; Baro 170 cm tegak, postur membungkuk sesuai canon. Jangan paksa dagu/bahu; kepala sekitar maksimal 1/6 tubuh, kaki dan mantel panjang sesuai sheet. Pertahankan senjata/cedera, tidak chibi/boneka.
- Clean plate tanpa teks/watermark/blur band; overlay subtitle Indonesia dan name card/title/ending post-only dalam 30 detik. Nama hanya sekali di debut. QC contact sheet setiap 1 detik + final decoded frame, playback penuh, audio & metadata. Voice fallback deskripsi yang sama sesuai Master A §3; jangan klaim voice match. Raw/final terpisah, tidak ada extra generate atau retry.
- Di GitHub, retrieve gambar aktual dari repo (jangan meminta upload semua ulang). Hanya PNG akhir target predecessor yang belum tersedia perlu diberikan pemilik. Semua crop bersifat turunan lokal non-destruktif; gambar resmi repo tidak diubah.

## Jalur cadangan LIGHTWEIGHT_3_IMAGE_MODE
Pilih hanya bila diinstruksikan/diizinkan pengguna, setelah status job sebelumnya terminal dan retry/kuota disetujui. Project video baru, no inherited failed context; dokumen/ledger tetap dipakai. Bind persis 3 gambar: prior accepted PNG-derived JPG (PNG asli tetap disimpan dan detail/dimensi tidak berubah), satu composite full-body dari dua karakter resmi yang relevan (baseline/rasio dewasa; tanpa teks, tanpa stretch), GRAPHIC_REFERENCE (Scene 6). Zero video, tidak lampirkan crop/PNG/jangkar keempat. Jika tiga gambar tidak cukup untuk state canon, STOP. Brief ringkas tetapi lengkap untuk target, exactly 30,000 detik 1280×720 16:9. No old audio, kedua Audio Locks, clean plate, overlay Indonesia/title/name card canon setelah generate. Visual contact sheet 1 detik + playback; segmentasikan dialog target per timestamp dan cek tiap baris tepat sekali sesuai naskah, bahasa, speaker, tidak ada duplikasi. PASS/FAIL/UNVERIFIED per item, PARTIAL bukan LOCKED atau gate PASS. Lihat Master A §3; metode bukan jaminan server dan tidak mengganti metode utama.

## Upload di akun Muse baru
1. Master Produksi Terpadu revisi 18.1.1 dan Skill 4.6.
2. README ini + 01_SCENE_HANDOFF_TEMPLATE.md yang sudah diisi menurut klip diterima terakhir.
3. CHARACTER_REFERENCE.jpg + sheet villain yang relevan, GRAPHIC_REFERENCE.jpg. Tambahkan keluarga/KARA hanya jika ada di target, logo untuk overlay sesuai jadwal.
4. Untuk fight: WEAPON_REFERENCE.jpg sebagai contoh historis, COMBAT_REFERENCE_STUDY_ONLY.jpg dan BATTLE_SKILL_REFERENCE_STUDY_ONLY.jpg sebagai pelajaran teknik saja; CINEMATIC_CAMERA_REFERENCE.jpg sebagai arahan kamera. Jangan bind gambar study-only ke generator, jangan salin desain/footage/koreografi khas atau audio karya lain.
5. PNG frame terakhir yang sebenarnya dari klip sebelumnya yang pengguna terima, dengan nama E##S##_LAST_FRAME.png. Opsional close-up senjata dari versi klip yang sama untuk memastikan ujung patah, grip, bentuk dan ukuran. Tidak perlu mengunggah MP4 dari akun lama. 
6. Voice ID/sampel identitas vokal melalui kanal khusus saja bila didukung; jika tidak tersedia, alternatif deskripsi usia/timbre/karakter suara atau dubbing terpisah harus sudah disetujui. QC dengarkan hasil; gambar tidak bisa menjaga suara identik. Jangan unggah scene bersuara sebagai input visual.

**Generator job:** PNG start frame (field start frame bila tersedia); gambar karakter/grafik yang relevan jika field mendukung. Semua contact sheet teknik, README, ledger, weapon historis dan dokumen adalah materi pemahaman/prompt, bukan alasan untuk bind tiap file ke generator. Clean plate wajib tanpa teks; seluruh logo/name card/subtitle/title/ending sesuai jadwal via editing, tidak blur band. Tidak ada video input dalam mode gambar: catat video-input count 0, stream/durasi N/A; verifikasi manifest dan tidak ada binding audio lama. Jika field start frame tidak didukung atau keadaan penting tidak dapat diverifikasi, STOP dan minta arahan; jangan diam-diam mengubah metode. Satu fresh job target setelah PASS.

## Daftar gambar dan asalnya
| File | Peran | Sumber |
|---|---|---|
| GRAPHIC_REFERENCE.jpg | Referensi utama grafis Scene 6, bukan pose awal | Scene 1-8.mp4, E01S06 = 150–180d; frame 151, 159, 163, 167, 171, 175d |
| CHARACTER_REFERENCE.jpg | Identitas Jin, Baro, Sena, Goro, Ren, Vorgan, Lila | Character sheet terbaru yang pengguna berikan (image(6).webp) |
| VILLAIN_REFERENCE_FLOOR_01-05.jpg | Penjaga lantai 1–5: Rakan, Brakka, Kairn, Zerath, Dargus | Character sheet pengguna (image(7).webp) |
| VILLAIN_REFERENCE_FLOOR_06-10.jpg | Lineup Veyk, Mordak, Nox, Sylvara, Silas, Gazan | The Floor: Villain Lineup.png |
| FAMILY_REFERENCE_RAI_MIRA.jpg | Identitas Rai dan Mira | Rai and Mira Character Lineup.png |
| KARA_REFERENCE.jpg | Lineup Orvak, Zarek, Vorgan | Kara character lineup: Orvak, Zarek, Vorgan.png; gambar Vorgan lama tanpa pedang, ikuti CHARACTER_REFERENCE untuk senjata Vorgan |
| COMBAT_REFERENCE_STUDY_ONLY.jpg | Pelajaran prinsip gerak dan framing saja | snaptik_7720811003860061453_v3.mp4, sampel 4, 10, 16, 40, 46, 64d |
| BATTLE_SKILL_REFERENCE_STUDY_ONLY.jpg | Pelajaran struktur manifestasi skill saja | Reference Fight.mp4, sampel 6, 14, 26, 30, 46, 49d |
| CINEMATIC_CAMERA_REFERENCE.jpg | Prinsip staging, framing, perpindahan perspektif | 1000219213.mp4, sampel 0, 2.5, 5, 12.5, 15, 17.5, 22.5, 29.5d |
| WEAPON_REFERENCE.jpg | Contoh bentuk/gagang/ujung patah dan kapak (historis, bukan anchor terbaru) | 1000219213.mp4, frame awal + crop detail |
| LOGO_THE_FLOOR.png | Logo resmi, overlay sesuai jadwal | The Floor amid smoke and embers.png |

Gambar merupakan ekstraksi/salinan aset tersedia; tidak mendesain ulang. Contact sheet dibuat dari sampel frame yang dibaca, bukan bukti telah memutar/QC seluruh gerakan atau audio sumber. Resolusi atau orientasi gambar referensi tidak mengubah output 16:9. Teks/subtitle/name card lama yang terlihat di gambar tidak boleh disalin. Penjaga musim lanjut yang belum punya gambar resmi perlu aset disetujui bila hadir. Untuk Brakka, bentuk kapak historis pada WEAPON_REFERENCE mungkin berbeda dari roster; gunakan bentuk terakhir yang disetujui dan canon, bukan mengganti kepala kapak berdasarkan contoh. Jangan gunakan video Scene 9 yang ditolak sebagai anchor.

## Cue visual untuk text-to-video
- **Graphic:** kepala putih bulat matte/cel-shading, line art tegas, proporsi ramping dewasa, bayangan 2D/natural, detail kain/senjata, lighting sinematik, ekspresi terbaca, bukan 3D boneka/plastik. Terapkan palette/desain resmi dan mata karakter sesuai state canon; Jin fase fight sekarang mata merah.
- **Fight:** tempo cepat real-time, footwork/dodge/parry/counter yang responsif, ayunan berakselerasi dengan transfer bobot, kontak senjata terbaca dan recoil/follow-through. Jangan tambah serangan atau skill di luar beat naskah, jangan slow motion/hit-stop, kontak palsu atau ayunan kosong berulang.
- **Skill:** bentuk signature, asal efek pada karakter/senjata, arah lintasan, anticipation singkat, release, kontak/reaksi dan decay. Efek mendukung aksi nyata, bukan sekadar glow generik/asap. Jin aura hitam-abu saat bertarung saja; semua aura OFF non-fight. Skill/seruan hanya sesuai unlock dan katalog.
- **Kamera:** low tracking mengikuti footwork, orbit terukur, whip pan pada ayunan, crane atau push-in bila relevan, sweep kembali untuk geografi arena. Gunakan foreground/parallax, sumbu ruang dan landmark, jangan wajib semua angle atau menyalin urutan kamera contoh. Kendalikan motion blur supaya senjata, tangan dan titik kontak masih terbaca. Semua cue di clock 0–30d.
- **Geometry:** karakter, kepemilikan/jumlah senjata, tangan anatomis dan grip, panjang relatif tangan/gagang, belahan ujung patah, ketebalan/warna/guard tetap stabil antar frame/cut. VFX bukan bilah pengganti. Jika Jin punya katana patah, jangan utuhkan atau pindahkan luka kiri anatomis ke kanan. Kenakan damage hanya sesuai canon; jangan menambah damage atau kontak yang tidak terjadi.

## Cara membuat PNG start frame (tanpa upload video ke akun baru)
Jika ada FFmpeg di komputer/akun sumber (bukan wajib instal di Muse), ekstrak frame terakhir dari versi klip yang benar-benar diterima:
```bash
ffmpeg -i "E02S08_APPROVED.mp4" -map 0:v:0 -an -sn -dn -fps_mode passthrough -f image2 -update 1 "E02S08_LAST_FRAME.png"
```
Gunakan nama keluaran baru, jangan timpa PNG yang sudah diterima. Command ini mendekode semua frame dan menyimpan frame terakhir sebagai gambar, tidak memodifikasi MP4. Alternatif: export frame terakhir dari video editor dan periksa bahwa frame benar-benar terakhir. Jika hitam/blank/tidak valid atau tidak memperlihatkan detail senjata, jangan redraw/reka; minta sumber/arahan atau close-up PNG tambahan dari klip yang sama. Simpan sumber dan ledger. Aset Scene 8 versi diterima belum tersedia saat menyusun pack ini; **PNG E02S08_LAST_FRAME.png tidak termasuk ZIP**, perlu diambil dari video final milik pengguna. Jangan mengambil frame kamera historis sebagai pengganti.

## Prompt ringkas saat pindah akun
Ini kelanjutan THE FLOOR. Pelajari Master 18.1.1, Skill 4.6.2, Visual Reference Pack serta ledger aktif. Target hanya [E##S##]. Gunakan PORTABLE_IMAGE_MODE, exact start frame dari klip terakhir disetujui, grafik Scene 6, desain resmi, Absolute Weapon Geometry Lock, Cross-Account Continuity Lock, battle skill & cinematic camera sesuai naskah. Zero video inputs, jangan minta upload MP4 lama. Fresh target job, Audio Isolation Lock + Silent Reference Input Lock, dialog Jepang/subtitle Indonesia target saja. Voice identity khusus atau alternatif yang pengguna setujui; jangan salin track lama. No weapon morph, swap, repair or wound reset; action fast, readable. Gunakan targeted full-body crops dan adult scale, clean plate POST_ONLY overlay, QC 1 detik + playback penuh; verifikasi anchor, ledger, actual bindings, previous job state dan lock sebelum submit. Generate satu standalone 30 detik 16:9 tanpa extension/previous_video, no auto retry, no regenerate LOCKED. Jika gagal/UNVERIFIED, STOP dan laporkan.

# THE FLOOR — Metode Generate Klip 30 Detik

**METODE UTAMA / SOP PRODUKSI ARC01 — berlaku untuk semua target sejak Master Revisi 20.0.0 · Skill 6.0.0 · Naskah Arc 1 Revisi 1.2**
Versi operasional diselaraskan dari file Muse yang dikirim pemilik (SHA-256 sumber: 88fb67a86a91898484fb5f3a1d152a4548a246976eca2387abeedd43df0b04a3). [Master](THE_FLOOR_MASTER_PRODUKSI_TERPADU.md) dan [Skill](Skill%20THE%20FLOOR%20Video%20Production.md) menetapkan aturan; naskah V1.2 tetap canon cerita tunggal. Penyesuaian di sini hanya menyelesaikan konflik implementasi, bukan mengganti cerita atau mengunci klip.

Dokumen ini mempertahankan metode yang menurut laporan Muse berhasil menghasilkan ARC01/E01S01 (dilaporkan LOCKED) dan revisi ARC01/OP01-A; contoh laporan historis, bukan bukti approval/file baru atau pembaruan checkpoint otomatis. Prinsip utamanya bukan prompt panjang, melainkan membuat tugas generator sesempit, sejelas, dan semudah diverifikasi mungkin.

> Metode ini meningkatkan peluang berhasil dan membuat kegagalan mudah didiagnosis. Metode ini bukan jaminan hasil sempurna: server dapat gagal, timing dapat bergeser, dan desain dapat menyimpang. Karena itu QC dan persetujuan pemilik tetap wajib.

---

## 1. Prinsip inti

1. **Satu klip, satu target.** Generate hanya satu scene/opening dalam satu job.
2. **Start frame adalah anchor utama.** Generator tidak perlu menebak lokasi, kostum, warna, dan komposisi awal.
3. **Referensi gambar diberi peran jelas.** Jangan mengunggah seluruh folder aset tanpa menjelaskan fungsi tiap gambar.
4. **Timeline dipecah per 5–10 detik.** Setiap jendela berisi aksi, kamera, ekspresi, dialog, dan keadaan akhir.
5. **Lock ditulis spesifik.** Jelaskan hal yang wajib ada dan hal yang dilarang.
6. **Generator dan post-production dipisah.** Teks, subtitle, name card, logo, dan normalisasi volume dikerjakan setelah render.
7. **QC berbasis bukti.** Periksa metadata, contact sheet per detik, frame terakhir, audio, dan deviasi dengan timestamp.
8. **Tidak retry otomatis.** Bila job gagal, pastikan job lama terminal, laporkan, lalu minta izin pemilik untuk percobaan baru.
9. **LOCKED hanya setelah pemilik menyetujui.** Hasil generate dan QC PASS/PARTIAL tidak otomatis menjadi LOCKED.

---

## 2. Format standar

- Standalone clip: **tepat 30,000 detik**
- Landscape: **16:9**
- Resolusi: **1280×720**
- Frame rate target: **24 FPS / 720 frame**
- Mode: **PORTABLE_IMAGE_MODE**
- Input visual: gambar diam saja (voice identity khusus terpisah hanya jika fitur dan izin mendukung; bukan audio scene lama)
- **Zero video inputs**
- Tanpa `extension`
- Tanpa `previous_video`
- Tanpa audio, subtitle, atau dialog dari scene sebelumnya
- Tanpa retry otomatis
- Repository tidak diubah tanpa instruksi pemilik

---

## 3. Urutan kerja

### Langkah 1 — Tentukan satu target

Contoh:

- `ARC01/E01S01 — Tanda di Pohon`
- `ARC01/OP01-A — Opening bagian A`

Jangan generate beberapa scene sekaligus. Jangan melanjutkan target lain tanpa instruksi eksplisit pemilik.

### Langkah 2 — Baca canon target

Baca hanya dokumen aktif:

- Master produksi terbaru
- Skill produksi terbaru
- Naskah aktif untuk target tersebut
- Checkpoint aktif
- Panduan visual reference pack

Jangan memakai naskah, checkpoint, dialog, progres, atau label produksi lama.

### Langkah 3 — Siapkan start frame

Gunakan salah satu:

- Start frame baru yang disetujui pemilik hanya untuk E01S01/OP01-A karena tak punya predecessor. Pada OP B/C gunakan anchor akhir OP sebelumnya bila continuity montage diperlukan; anchor shot baru yang disetujui hanya bila cut simbolik tertulis.
- Frame terakhir persis dari klip ARC01 sebelumnya yang sudah disetujui/LOCKED.

Start frame yang baik menentukan:

- Lokasi dan waktu
- Komposisi kamera awal
- Desain dan kostum karakter
- Palet warna
- Objek penting, misalnya lambang KARA, katana, atau syal merah
- Suasana dan pencahayaan

Jangan membuat predecessor fiktif. Bila frame predecessor yang wajib tidak ada, minta frame akhir aktual versi approved dari pemilik, atau klip approved untuk ekstraksi PNG di luar generator. Tidak memakai gambar rekaan untuk mengganti kontinuitas. S02 memakai S01 episode yang sama, bukan frame opening; S01 E02+ dari S12 episode sebelumnya.

### Langkah 4 — Siapkan referensi karakter seperlunya

**Targeted Reference Input Lock:** gunakan crop full-body tanpa label dari sheet resmi hanya untuk karakter relevan bila anchor belum cukup mengunci identitas/scale. Selalu pelajari GRAPHIC_REFERENCE E01S06 (style saja); bind gambar style tambahan bila anchor belum cukup. Anchor-only boleh hanya jika semua desain/continuity/style target sudah terikat dengan baik dan karakter wajib tidak hilang. Mode utama jumlah input minimum yang cukup, bukan wajib tiga atau empat.

Contoh susunan input:

1. Start frame — anchor lokasi, komposisi, kostum, dan suasana.
2. Crop Jin — desain dan proporsi Jin.
3. Crop Rai — desain dan proporsi Rai.
4. Graphic reference — hanya gaya visual, bukan pose/plot/audio.

Jangan mengirim seluruh character sheet bila hanya satu atau dua karakter yang relevan. Crop karakter yang dibutuhkan dan hilangkan label nama agar generator tidak membakar teks ke video. Berbeda dari mode utama, Lightweight 3-Image Fallback hanya jika masalah input/server, job sebelumnya terminal/no pending, izin percobaan baru dari pemilik: tepat (1) JPG ringan dari frame akhir aktual yang disetujui (atau anchor baru approved E01S01/OP01-A), (2) satu composite full-body karakter relevan tanpa label, (3) GRAPHIC_REFERENCE. Zero video; jangan menyebut tiga gambar biasa sebagai fallback otomatis.

### Langkah 5 — Buat production sheet target

Sebelum generate, tulis:

- Target dan versi canon
- Input gambar dan peran masing-masing
- Timeline per 5–10 detik (subjendela dari beat canon; jangan mengubah slot naskah)
- Gerakan kamera
- Ekspresi dan posisi karakter
- Dialog persis dan pembicaranya
- Subtitle persis
- Keadaan senjata, luka, kostum, dan properti
- Aura ON/OFF
- Skill yang boleh/tidak boleh muncul
- SFX, ambience, dan musik
- Overlay post-production dan timing-nya
- Keadaan akhir klip
- Hal yang dilarang

### Langkah 6 — Generate satu kali

Kirim satu brief terstruktur dengan semua input gambar dan perannya.

Jangan menambahkan target lain, dialog tambahan, karakter tambahan, atau aksi di luar naskah.

### Langkah 7 — Post-production

Pisahkan pekerjaan berikut dari generator:

- Subtitle Indonesia
- Name card
- Judul episode
- Logo opening
- Ending card
- Normalisasi volume sesuai Audio Loudness & Dialogue Clarity Lock (target -14 LUFS-I, rentang -15 sampai -13; max -1 dBTP; dengar playback normal, jaga bisikan/hening)
- Bila generator secara tak terhindarkan menambahkan audio opening, catat raw deviation lalu mute/remove seluruh audio dalam post tanpa mengubah visual/durasi agar hasil silent clean plate; tidak membuat musik sementara
- Perbaikan overlay tanpa regenerate visual

Untuk mengganti overlay, bangun ulang final dari raw clean plate agar overlay lama tidak dobel atau berbayang.

### Langkah 8 — QC

Periksa:

- Durasi, resolusi, aspek, FPS, jumlah frame, dan stream metadata
- Contact sheet raw/final per detik 0–29
- Frame terakhir persis
- Playback visual penuh
- Playback audio penuh dan transkripsi/segmentasi; bila akses tidak tersedia catat UNVERIFIED, jangan mengklaim audio PASS
- Jumlah, urutan, wording, dan pembicara dialog
- Timing subtitle dan overlay
- Desain/proporsi karakter
- Tangan hitam polos dan tidak adanya kulit/anatomi manusia
- Kostum, senjata, luka, dan properti
- Aura dan skill
- Kamera dan keterbacaan aksi
- Keadaan akhir
- Spoiler untuk opening

Gunakan status jujur:

- `PASS`
- `PARTIAL`
- `UNVERIFIED`
- `FAIL`

Tulis timestamp untuk setiap deviasi. Jangan mengklaim sesuatu terverifikasi bila hanya terlihat dari contact sheet atau tidak dapat didengar/ditranskripsi.

### Langkah 9 — Revisi terarah

Bila hasil meleset, revisi hanya masalah yang ditemukan setelah izin pemilik, job sebelumnya terminal bila perlu render baru. Jangan mengubah klip LOCKED atau target lain tanpa instruksi eksplisit.

Contoh:

- Dialog akhir salah pembicara: kunci pembicara offscreen, kamera dari belakang, mulut karakter di layar tertutup/tidak terlihat.
- Volume terlalu pelan: normalisasi audio di post, jangan regenerate visual.
- Name card kurang bagus: ganti overlay dari clean plate, jangan regenerate scene.
- Jin terlalu manusia: gunakan crop sheet resmi dan larangan anatomi manusia yang eksplisit.

### Langkah 10 — LOCKED dan frame terakhir

Setelah pemilik menyetujui:

1. Tandai target `LOCKED`.
2. Simpan file final yang disetujui.
3. Ekstrak frame terakhir persis sebagai PNG.
4. Catat nama file, format, dan SHA-256 bila perlu.
5. Gunakan frame terakhir itu sebagai anchor kontinuitas berikutnya.
6. Jangan regenerate klip LOCKED kecuali pemilik meminta revisi.

---

## 4. Stickman Identity Lock — desain karakter

Ikuti proporsi sheet resmi, bukan anatomi manusia realistis.

### Jin

- Stickman dewasa muda sesuai sheet resmi (usia cerita/voice dewasa muda, bukan chibi/anak/tua, bukan manusia realistis)
- Kepala bulat putih matte sesuai ukuran sheet resmi, bukan rasio kepala literal/karikatur yang menyimpang
- Wajah sederhana: dua mata tajam berwarna merah dan mulut garis sangat kecil bila perlu
- Ikat kepala merah dengan ekor kain panjang
- Syal merah besar
- Mantel hitam panjang ramping dengan trim/rim merah
- Lengan dan kaki stick hitam ramping
- Tangan hitam polos sederhana
- Katana baja biasa dengan gagang hitam-merah pada state yang mengharuskannya (misalnya opening simbolik); scene cerita awal memakai pedang kayu latihan. Kondisi fisik saat target selalu mengikuti ledger canon (utuh/patah/bilah berbeda), tidak reset.

Jangan membuat Jin menjadi:

- Pria dewasa realistis
- Berotot atau berbahu lebar seperti manusia
- Berwajah anime manusia dewasa
- Memiliki hidung, telinga, bibir, rahang, alis manusia, bulu mata, atau rambut manusia

> Pelajaran produksi: brief “pria dewasa 175 cm, kepala 1/6 tinggi” dapat membuat generator menghumanisasi Jin. Gunakan proporsi visual sheet resmi sebagai acuan utama. Master 20/Skill 6 mengatur implementasi: angka tinggi/rasio di naskah hanya konteks skala dunia, bukan prompt anatomi literal; tetap umur cerita, relative scale, mata merah dan desain official. Jambul/rambut stylized resmi tetap dipertahankan.

### Rai

- Kepala bulat putih matte dengan jambul kecil
- Wajah sederhana dua mata tajam
- Mantel hitam panjang trim emas-oker
- Sash krem
- Lengan/kaki stick hitam
- Tangan hitam polos sederhana

### Semua karakter

- Kepala putih matte
- Tangan hitam polos/gelap sederhana
- **Tidak ada kulit tangan manusia**
- Tidak ada warna kulit manusia
- Tidak ada jari realistis, kuku, atau telapak kulit
- Tidak ada wajah manusia realistis

Larangan kulit manusia juga berlaku untuk tangan keluarga pada shot lentera, meja makan, atau close-up properti.

---

## 5. Lock scene cerita

- Dialog hanya bahasa Jepang sesuai naskah.
- Subtitle Indonesia persis naskah dan ditambahkan di post-production.
- Setiap baris diucapkan tepat satu kali oleh pembicara yang benar.
- Bahasa Indonesia tidak diucapkan.
- SFX, ambience, dan soundtrack dibuat baru khusus scene target.
- **Audio Isolation Lock:** jangan memakai audio scene sebelumnya. **Silent Reference Input Lock:** zero video, tidak bind audio/subtitle lama. Dedicated voice identity saja bila fitur/otorisasi mendukung, bukan dialog sebelumnya.
- Musik merendah saat dialog.
- Volume final harus jelas terdengar pada speaker ponsel volume wajar tanpa clipping.
- **Audio Loudness & Dialogue Clarity Lock:** target **-14 LUFS integrated** (-15 sampai -13 LUFS-I, untuk scene bersuara lazim) true peak maksimum **-1 dBTP**, tanpa clipping, musik/SFX duck saat dialog; preserve intentional quiet/whisper. Ukur bila ada alat, jika tidak UNVERIFIED; koreksi post audio saja atas izin, tidak regenerate visual. Raw opening silent, target loudness untuk final mix saja.
- Aura hanya ON saat fight aktif; selain itu OFF.
- Skill hanya muncul bila tertulis pada beat target.
- Senjata tidak berubah bentuk, berpindah tangan secara ajaib, pulih, atau terduplikasi.

### Offscreen Speaker Lock — wajib bila suara offscreen

Bila dialog berasal dari karakter offscreen:

- Sebutkan nama pembicara secara eksplisit.
- Bedakan timbre dan jarak suaranya dari karakter di layar.
- Karakter di layar tidak boleh mengucapkan baris tersebut.
- Gunakan shot belakang/over-the-shoulder bila sesuai beat canon; jangan mengganti cut/aksi wajib.
- Mulut karakter di layar harus tertutup atau tidak terlihat selama baris offscreen.
- QC frame selama subtitle baris tersebut.

---

## 6. Lock opening

Opening terdiri dari tiga klip standalone:

- `OP01-A`
- `OP01-B`
- `OP01-C`

Masing-masing tepat 30 detik. Urutan tayang tiap episode:

`S01 → Opening 90 detik → S02–S12`

Aturan opening:

- Raw visual clean plate
- Tanpa teks, logo, title, name card, subtitle, atau tulisan Season 1
- Tanpa dialog dan voice
- Tanpa SFX, ambience, dan soundtrack pada raw; jika generator otomatis menambahkan audio, laporkan deviasi lalu remove/mute di post agar silent final tanpa mengubah durasi/visual
- Musik opening original 90 detik dibuat terpisah setelah visual disetujui dan pemilik memintanya
- Logo resmi ditambahkan di post-production pada OP01-C
- Montage simbolik, bukan kejadian literal
- Tanpa spoiler kematian, pengkhianatan, nama/nomor lantai, nama jurus, katana patah, api jurus, desa terbakar, atau pertarungan final literal
- Aura hanya ON pada fight simbolik yang tertulis

---

## 7. Template brief generate

Gunakan struktur berikut dan ganti bagian dalam kurung siku.

```markdown
Buat SATU klip standalone [TARGET] dari THE FLOOR Arc 1: Menara Iblis,
sesuai Master [versi], Skill [versi], dan Naskah [versi].
Fokus hanya pada target ini.

INPUT GAMBAR DAN PERANNYA:
1. [Start frame] — anchor lokasi, komposisi, kostum, warna, dan suasana.
2. [Crop karakter A jika diperlukan] — desain dan proporsi [karakter A].
3. [Crop karakter B jika diperlukan] — desain dan proporsi [karakter B].
4. [Graphic reference bila perlu] — gaya visual saja, bukan pose/plot/audio.

MODE DAN FORMAT:
- PORTABLE_IMAGE_MODE, zero video inputs.
- Tanpa extension, previous_video, audio lama, atau subtitle lama. Audio Isolation Lock + Silent Reference Input Lock.
- Audio Loudness Lock on final story mix (-14 LUFS-I, max -1 dBTP); opening raw silent.
- Satu percobaan generate; jangan retry otomatis bila gagal.
- Tepat 30,000 detik, landscape 16:9, 1280×720, target 24 FPS.
- Verifikasi metadata aktual.
- Jangan mengubah repository.

DESAIN KARAKTER:
- Ikuti crop sheet resmi secara visual.
- Kepala bulat putih matte, wajah sederhana, tangan hitam polos.
- Tidak ada kulit manusia, wajah manusia realistis, hidung, bibir,
  bulu mata, atau anatomi manusia dewasa.
- [Desain spesifik tiap karakter]
- [Keadaan kostum, senjata, luka, dan properti]

LOCK:
- Clean plate tanpa teks/subtitle/name card/logo/watermark.
- Overlay hanya melalui post-production.
- Aura [ON/OFF sesuai beat].
- [Skill yang boleh muncul]
- [Hal yang dilarang]

TIMELINE:
00–10 detik: [aksi, kamera, ekspresi, dialog, SFX]
10–20 detik: [aksi, kamera, ekspresi, dialog, SFX]
20–30 detik: [aksi, kamera, ekspresi, dialog, end state]

DIALOG DAN AUDIO:
- [Pembicara, ekspresi, baris Jepang persis]
- Subtitle Indonesia post-production: “[subtitle persis]”
- [SFX, ambience, musik, dan volume / loudness post; opening silent]
- [Offscreen speaker: karakter visible diam/mulut tidak terlihat saat baris offscreen, bila relevan]
- Setiap baris tepat satu kali oleh pembicara yang benar.

QC:
- Metadata, contact sheet 0–29 detik, frame terakhir, playback penuh.
- Periksa desain, tangan, kostum, senjata, aura, dialog, subtitle,
  overlay, kamera, dan end state.
- Laporkan PASS/PARTIAL/UNVERIFIED/FAIL dengan timestamp.
- Belum LOCKED sebelum pemilik menyetujui.
```

Untuk opening, timeline dapat dipecah menjadi enam jendela 5 detik dan bagian dialog/audio diganti lock silent clean plate.

---

## 8. Contoh penerapan yang berhasil

### ARC01/E01S01 — Tanda di Pohon

Laporan Muse: input awal hanya satu start frame yang telah menampilkan Rai, jalan hutan dan lambang KARA. Ini contoh kebutuhan visual cukup, bukan kewajiban memakai satu gambar setiap target.

Timeline:

- 00–10: Rai berjalan, berhenti, kamera push-in ke lambang dan ekspresi.
- 10–20: Rai memeriksa guratan dan jejak kaki, lalu mengucapkan baris Jepangnya.
- 20–30: Rai mengikis lambang, menutup bekasnya, mendengar lonceng dan Jin offscreen, lalu berjalan pulang.

Post-production:

- Name card `RAI | AYAH JIN`
- Subtitle Indonesia
- Normalisasi volume ke sekitar -14,48 LUFS

Menurut laporan Muse, hasil akhir disetujui pemilik dan ditandai LOCKED. Laporan itu tidak otomatis mengubah ledger GitHub; gunakan versi final aktual yang dikonfirmasi pemilik untuk anchor.

### ARC01/OP01-A — Opening bagian A

Input:

1. Start frame tangan Jin, gagang katana, dan syal merah.
2. Crop resmi Jin.
3. Crop resmi Rai.

Timeline enam shot:

- 00–05: Gagang katana dan syal merah.
- 05–10: Jin dari belakang di pegunungan berkabut.
- 10–15: Wide pegunungan dan siluet menara jauh.
- 15–20: Lentera dan tangan hitam keluarga menyiapkan mangkuk.
- 20–25: Latihan simbolik Rai–Jin.
- 25–30: Mata merah Jin menuju pantulan bilah baja.

Laporan Muse: final OP01-A berupa silent clean plate tanpa teks/logo. Status LOCKED hanya setelah persetujuan aktual pemilik; logo final hanya OP01-C post.

---

## 9. Kegagalan dan cara menanganinya

### Server sibuk / HTTP 500

- Pastikan tidak ada file hasil dan job sudah terminal.
- Jangan retry otomatis.
- Laporkan kegagalan.
- Minta izin pemilik untuk satu percobaan baru.
- Gunakan brief dan input yang sama kecuali ada alasan produksi untuk mengubahnya.

### Karakter menjadi manusia

Penyebab umum: brief terlalu menekankan tinggi badan, anatomi dewasa, atau wajah anime manusia.

Perbaikan:

- Lampirkan crop sheet resmi karakter.
- Sebutkan proporsi sheet secara visual.
- Larang hidung, bibir, bulu mata, rahang, kulit, dan tubuh manusia realistis.
- Kunci tangan hitam polos.

### Dialog salah pembicara

Perbaikan:

- Tulis pembicara dan karakter yang diam secara eksplisit.
- Gunakan suara offscreen yang berbeda dan lebih jauh.
- Gunakan kamera belakang karakter di layar.
- Pastikan mulut karakter di layar tertutup/tidak terlihat.
- QC frame selama baris tersebut.

### Volume terlalu pelan

Perbaikan di post-production:

- Normalisasi sekitar -14 LUFS integrated.
- True peak maksimal sekitar -1 dBTP.
- Pastikan dialog jelas di speaker ponsel.
- Jangan regenerate visual hanya untuk volume.

### Overlay jelek atau salah

Perbaikan di post-production:

- Bangun ulang dari raw clean plate.
- Jangan menimpa overlay baru di atas overlay lama.
- Periksa frame sebelum, saat, dan sesudah overlay.

### Timing shot bergeser

- Catat timestamp aktual pada QC.
- Jangan mengklaim timeline tepat bila contact sheet menunjukkan pergeseran.
- Minta keputusan pemilik: terima sebagai deviasi minor atau revisi terarah. Jangan menambah/memotong durasi demi menyamarkan timing.

---

## 10. Checklist sebelum generate

- [ ] Satu target jelas
- [ ] Canon aktif sudah dibaca
- [ ] Start frame disetujui
- [ ] Referensi karakter relevan dan tanpa label; grafis E01S06 dipelajari; bind bila anchor tidak cukup; actual binding diverifikasi
- [ ] Peran tiap gambar ditulis
- [ ] Timeline 30 detik lengkap
- [ ] Dialog dan pembicara persis
- [ ] Aura/skill sesuai beat
- [ ] Senjata/luka/kostum sesuai ledger
- [ ] Larangan desain ditulis
- [ ] Clean plate dan overlay post-production jelas
- [ ] Audio baru/silent opening jelas
- [ ] Tidak ada video input
- [ ] Tidak ada retry otomatis
- [ ] QC dan status LOCKED dijelaskan

## 11. Checklist setelah generate

- [ ] File benar-benar ada
- [ ] Durasi tepat 30,000 detik
- [ ] Resolusi 1280×720
- [ ] FPS dan frame count terverifikasi
- [ ] Contact sheet 0–29 detik diperiksa
- [ ] Frame terakhir diperiksa
- [ ] Desain karakter sesuai sheet
- [ ] Tidak ada kulit manusia
- [ ] Dialog/speaker benar atau ditandai UNVERIFIED
- [ ] Subtitle/overlay tajam dan tidak dobel
- [ ] Volume jelas tanpa clipping, catat actual LUFS-I/true peak atau UNVERIFIED; opening benar-benar sunyi
- [ ] Deviasi dicatat dengan timestamp
- [ ] Pemilik menyetujui sebelum LOCKED
- [ ] Frame terakhir PNG disimpan setelah LOCKED

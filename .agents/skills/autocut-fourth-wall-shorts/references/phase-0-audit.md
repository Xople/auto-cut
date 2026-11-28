# Audit Fase 0

Audit dilakukan pada 28 November 2026 di checkout AutoCut `D:/Dev/.Projects/AutoCut`, basis `329a5f5`. Checkout terpisah di `C:/Users/user/OneDrive/Documents/ChatGPT/AutoCut` hanya berisi metadata Git saat audit.

## Peta Go

| Area | Lokasi dan tanggung jawab |
| --- | --- |
| Entry point dan config | `cmd/server/main.go` merakit server lokal. `internal/config/config.go` memuat konfigurasi termasuk `FFmpegPath`. |
| HTTP | `internal/api/handlers.go` mendaftarkan route. `internal/api/projects.go` memuat project, menyimpan timeline, mengimpor aset, dan menangani siklus export termasuk event, status terbaru, serta unduhan. |
| Service dan penyimpanan | `internal/project/service.go` mengelola project, timeline, serta direktori aset dan export. `internal/db/project.go` menyimpan data project dan timeline. `internal/models/timeline.go` mendefinisikan timeline editor saat ini. |
| Media dan render | `internal/media/ffmpeg.go` membungkus FFmpeg. `internal/media/inspect.go` menjalankan ffprobe untuk metadata sumber. `internal/render/render.go` sudah membangun filter graph berbasis file, mengomposisi overlay, dan melaporkan progres FFmpeg. `internal/captions/ass.go` mendukung caption ASS. |

## Peta Vue 3

| Area | Lokasi dan tanggung jawab |
| --- | --- |
| Entry point dan layar | `web/src/main.ts` memasang Pinia. `web/src/App.vue` menghubungkan `ProjectLauncher.vue`, `EditorWorkspace.vue`, dan dialog export. |
| Preview dan pengeditan | `web/src/components/PreviewStage.vue` menyinkronkan `<video>` dengan playhead dan memasang overlay. `OverlayPreview.vue`, `CaptionPreview.vue`, `TimelinePanel.vue`, dan `PropertiesPanel.vue` menjadi rujukan untuk UI beat. |
| State dan composable | `web/src/stores/editor.ts` mengelola state editor dan penyimpanan timeline. `web/src/lib/previewDrag.ts` dan `web/src/lib/workspaceLayout.ts` menyediakan composable yang sudah dipakai editor. |
| Kontrak dan HTTP | `web/src/types.ts` memuat tipe data AutoCut. `web/src/api.ts` membungkus panggilan simpan timeline, akses aset, dan export. |

## Aset Xish

Aset berada di `D:/Dev/.Projects/BRollEngine`. Sumber visualnya adalah `src/xish_svg_rigging_remotion_studio.tsx`. Untuk ekspor pose, komponen `XishCharacterSvg` di `src/lib/xish.tsx` sudah menyediakan versi render-only. Hubungan kedua file dijelaskan di `knowledge/16-xish-character.md` di BRollEngine.

SVG dibentuk oleh TSX dengan `viewBox="0 0 800 1020"`. SVG sudah bergrup untuk badan dan kaki, lengan, kepala dan telinga, serta fitur wajah. Bentuk mulut ditentukan oleh `expression` dan `mouthOpen` dalam grup wajah. Posisi tangan yang melewati dagu memiliki grup gambar terpisah di depan kepala. Ekspor satu SVG statis per varian bisa memakai grup yang sudah ada tanpa memecah sumber per anggota tubuh.

| Pose MVP | Kandidat di BRollEngine |
| --- | --- |
| `netral` | `original` paling dekat dari pose dasar, dengan ekspresi skeptis dan tangan menyentuh hidung. Pose netral perlu disepakati. |
| `kaget` | `shocked` sudah tersedia. |
| `nunjuk` | `pointing` sudah tersedia. |
| `menghadap_kamera` | Belum ada preset khusus. `deadpan` bisa dijadikan titik awal dengan arah tatapan dipusatkan. |

Uji di memori menghasilkan SVG yang bisa diparse sebagai XML untuk semua enam preset dan kedua nilai `mouthOpen` (0 dan 1). Lima preset berubah bentuk. `deadpan` memakai garis mulut tetap saat `talking` dimatikan. Pada `shocked`, mulut tetap berbentuk elips saat `mouthOpen=0`. Varian mulut tertutup untuk pose tersebut perlu keputusan visual sebelum ekspor pose MVP.

## Alat dan kontrak

- Skill acuan `fourth-wall-shorts` dan contoh `b1`–`b7` belum ditemukan di AutoCut, BRollEngine, atau direktori skill pengguna yang diperiksa. Skema dan aturan persisnya diperlukan sebelum Fase 1.
- `ffmpeg` dan `ffprobe` 8.0.1 berjalan dari `D:/Dev/package/ffmpeg/bin`. Uji dengan video sintetis berhasil menjalankan `-filter_complex_script`.
- `resvg` dan `rsvg-convert` belum ditemukan di PATH atau direktori paket alat lokal yang diperiksa. Rasterisasi pose belum diuji.

## Input untuk melanjutkan

1. Untuk Fase 1, di mana skill acuan `fourth-wall-shorts` atau dokumen yang memuat skema serta contoh `b1`–`b7`?
2. Untuk Fase 2, konfirmasi apakah pose `original` cocok sebagai netral, apakah tatapan `deadpan` yang dipusatkan cocok untuk kamera, dan seperti apa mulut tertutup pada pose kaget.

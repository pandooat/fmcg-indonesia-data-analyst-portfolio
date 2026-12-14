"""Render Presentasi Khusus Audiens Non-Teknis (4 Slide, 16:9 Vector PDF)
untuk Portfolio Project #1 — Penjualan, Distribusi & Promosi FMCG Indonesia.
Bahasa sehari-hari yang mudah dipahami HR, Direksi non-IT, dan pebisnis umum.
Output: deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf
"""

from __future__ import annotations

from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DECK_DIR = ROOT / "deck"
PREV_DIR = DECK_DIR / "previews_nonteknis"
PREV_DIR.mkdir(parents=True, exist_ok=True)


def build_html() -> str:
    return """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<title>Presentasi Non-Teknis Proyek #1 — Audit Penjualan &amp; Distribusi FMCG</title>
<style>
  @page { size: 1600px 900px; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, sans-serif;
    background: #DCE8E4;
    color: #0F2620;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .slide {
    width: 1600px; height: 900px;
    background: linear-gradient(180deg, #F9FCFB 0%, #EEF5F2 100%);
    position: relative; overflow: hidden;
    page-break-after: always;
    display: flex; flex-direction: column;
  }
  .slide:last-child { page-break-after: auto; }

  .hdr {
    height: 92px; background: #0B1F1A; border-bottom: 5px solid #0D9488;
    padding: 16px 44px; display: flex; justify-content: space-between; align-items: center; flex-shrink: 0;
  }
  .hdr-l { display: flex; align-items: center; gap: 18px; }
  .hdr-bar { width: 7px; height: 52px; border-radius: 4px; background: #10B981; }
  .hdr-kicker { font-size: 13px; font-weight: 700; letter-spacing: 1.3px; color: #6EE7B7; text-transform: uppercase; margin-bottom: 4px; }
  .hdr-title { font-size: 27px; font-weight: 800; color: #FFFFFF; line-height: 1.15; }
  .hdr-pill { background: #163930; border: 1px solid #2A6656; color: #C1E6DA; font-size: 13px; font-weight: 700; padding: 8px 16px; border-radius: 999px; white-space: nowrap; }

  .body { flex: 1; padding: 26px 44px 20px 44px; display: flex; flex-direction: column; gap: 20px; overflow: hidden; }
  .ftr { height: 40px; padding: 0 44px; background: #E6F0EC; border-top: 1px solid #CFE0DA; display: flex; justify-content: space-between; align-items: center; font-size: 13px; color: #4E6B62; font-weight: 600; flex-shrink: 0; }

  .story-banner {
    background: #FFFFFF; border: 1.5px solid #CFE0DA; border-left: 7px solid #0D9488;
    border-radius: 14px; padding: 20px 26px; box-shadow: 0 4px 14px rgba(11, 31, 26, 0.05);
  }
  .story-banner h2 { font-size: 21px; font-weight: 800; color: #0B1F1A; margin-bottom: 8px; }
  .story-banner p { font-size: 16.5px; line-height: 1.52; color: #243F38; }

  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; flex: 1; min-height: 0; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; flex: 1; min-height: 0; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }

  .big-card {
    background: #FFFFFF; border: 1.5px solid #D3E3DD; border-top: 6px solid #0D9488;
    border-radius: 16px; padding: 22px 24px; display: flex; flex-direction: column; justify-content: space-between;
    box-shadow: 0 5px 16px rgba(11, 31, 26, 0.05);
  }
  .big-card.rose { border-top-color: #D92D46; }
  .big-card.amber { border-top-color: #D97706; }
  .big-card.emerald { border-top-color: #10B981; }
  .bc-tag { font-size: 12.5px; font-weight: 800; letter-spacing: 0.8px; text-transform: uppercase; color: #0F766E; margin-bottom: 8px; }
  .big-card.rose .bc-tag { color: #D92D46; }
  .big-card.amber .bc-tag { color: #B45309; }
  .bc-num { font-size: 42px; font-weight: 900; color: #0B1F1A; line-height: 1.08; margin: 4px 0 10px 0; }
  .big-card.rose .bc-num { color: #D92D46; }
  .big-card.emerald .bc-num { color: #0D9488; }
  .bc-h { font-size: 19px; font-weight: 800; color: #0B1F1A; margin-bottom: 10px; line-height: 1.25; }
  .bc-p { font-size: 15.5px; line-height: 1.5; color: #27443C; }
  .bc-foot { margin-top: 14px; padding-top: 12px; border-top: 1px dashed #CFE0DA; font-size: 14px; font-weight: 700; color: #0F766E; }
  .big-card.rose .bc-foot { color: #BE123C; }

  .bar-row { margin-top: 12px; display: flex; flex-direction: column; gap: 11px; }
  .bar-item { display: flex; flex-direction: column; gap: 4px; }
  .bar-lbl { display: flex; justify-content: space-between; font-size: 14px; font-weight: 700; color: #163029; }
  .bar-track { height: 18px; background: #EAF2EF; border-radius: 99px; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 99px; }

  .analogy {
    background: #0B1F1A; color: #ECFDF5; border-radius: 14px; padding: 18px 26px;
    display: flex; align-items: center; gap: 20px; flex-shrink: 0;
  }
  .analogy-badge { background: #10B981; color: #06251C; font-size: 13px; font-weight: 900; padding: 8px 16px; border-radius: 99px; text-transform: uppercase; white-space: nowrap; }
  .analogy p { font-size: 16px; line-height: 1.45; color: #D9F2E8; }
  .analogy strong { color: #FFFFFF; }

  .vs-box { background: #F5FAF8; border: 1px solid #CFE0DA; border-radius: 12px; padding: 14px 18px; margin-top: 12px; }
  .vs-row { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; padding: 7px 0; border-bottom: 1px solid #DFECE7; font-size: 14.5px; font-weight: 600; }
  .vs-row span:last-child { white-space: nowrap; text-align: right; flex-shrink: 0; }
  .vs-row:last-child { border-bottom: none; }
  .bad { color: #D92D46; font-weight: 800; }
  .good { color: #0D9488; font-weight: 800; }

  .step-num { display: inline-flex; width: 38px; height: 38px; border-radius: 50%; background: #0B1F1A; color: #6EE7B7; font-size: 18px; font-weight: 900; align-items: center; justify-content: center; margin-bottom: 10px; }
  .bullet-clean { list-style: none; display: flex; flex-direction: column; gap: 10px; margin-top: 8px; }
  .bullet-clean li { font-size: 15px; line-height: 1.45; color: #243F38; padding-left: 18px; position: relative; }
  .bullet-clean li::before { content: "•"; color: #0D9488; font-weight: 900; font-size: 20px; position: absolute; left: 0; top: -3px; }

  .gloss-card {
    background: #FFFFFF; border: 1.5px solid #D3E3DD; border-left: 5px solid #0D9488;
    border-radius: 14px; padding: 18px 20px; display: flex; flex-direction: column; gap: 8px;
  }
  .gloss-term { font-size: 17px; font-weight: 900; color: #0B1F1A; }
  .gloss-aka { font-size: 13px; font-weight: 700; color: #0D9488; text-transform: uppercase; letter-spacing: 0.5px; }
  .gloss-desc { font-size: 14.5px; line-height: 1.48; color: #2B473F; }
</style>
</head>
<body>

<!-- SLIDE 1: CERITA & MASALAH UTAMA -->
<section class="slide">
  <div class="hdr">
    <div class="hdr-l">
      <div class="hdr-bar"></div>
      <div>
        <div class="hdr-kicker">Proyek #1 · Edisi Presentasi Non-Teknis (Bahasa Bisnis Sehari-hari)</div>
        <div class="hdr-title">Omzet Naik 16% Jadi Rp57,9 Miliar — Tapi Kenapa Masih Ada Uang Bocor?</div>
      </div>
    </div>
    <span class="hdr-pill">SLIDE 1 / 4 · GAMBAR BESAR</span>
  </div>

  <div class="body">
    <div class="story-banner">
      <h2>Cerita Singkatnya: Penjualan di Kertas Terlihat Bagus, Tapi Di Lapangan Ada 3 Masalah Tersembunyi</h2>
      <p>Bayangkan sebuah perusahaan produk kebutuhan sehari-hari di Indonesia yang menjual barang lewat <strong>Warung, Grosir, Minimarket, dan Toko Online</strong>. Sepanjang 2025, penjualan bersih tumbuh sehat <strong>+16,1%</strong>. Namun saat kami memeriksa jalur barang dari pabrik → gudang distributor → toko, ternyata ada barang yang <strong>menumpuk sampai hampir kedaluwarsa di Jawa</strong>, sementara <strong>rak toko di Kalimantan kosong</strong>, dan promo diskon besar di Minimarket justru <strong>rugi ratusan juta rupiah</strong>.</p>
    </div>

    <div class="grid-3">
      <div class="big-card emerald">
        <div>
          <div class="bc-tag">Kabar Baik · Pertumbuhan Sehat</div>
          <div class="bc-num">Rp57,9 M</div>
          <div class="bc-h">Penjualan Bersih Naik +Rp8,0 Miliar</div>
          <p class="bc-p">Setelah membuang 453 catatan barang retur, lebih dari separuh pertumbuhan (<strong>52%</strong>) benar-benar datang dari makin banyaknya produk yang dibeli konsumen — bukan sekadar menaikkan harga.</p>
        </div>
        <div class="bc-foot">Sumber: 30% kenaikan harga · 18% pembeli naik ke kemasan besar</div>
      </div>

      <div class="big-card rose">
        <div>
          <div class="bc-tag">Kabar Buruk · Kebocoran Uang</div>
          <div class="bc-num">Rp388 Jt</div>
          <div class="bc-h">Margin Bocor di 2 Tempat Sekaligus</div>
          <p class="bc-p"><strong>Rp173,1 Juta</strong> terancam hangus karena barang menumpuk terlalu lama di gudang Jawa Timur &amp; Jawa Barat, ditambah <strong>Rp215,1 Juta rugi bersih</strong> dari promo diskon terlalu dalam di Minimarket.</p>
        </div>
        <div class="bc-foot">Bisa langsung dihentikan dalam 30–60 hari ke depan</div>
      </div>

      <div class="big-card">
        <div>
          <div class="bc-tag">Peluang Emas · Tambahan Omzet</div>
          <div class="bc-num">+Rp4,56 M</div>
          <div class="bc-h">Tambahan Omzet per Tahun di Luar Jawa</div>
          <p class="bc-p">Di Sumatera &amp; Sulawesi, produk kita <strong>sangat disukai pembeli</strong> saat tersedia di toko — tetapi baru separuh toko besar (~51%) yang menjualnya. Masuk ke 70% toko langsung mencetak omzet besar.</p>
        </div>
        <div class="bc-foot">Tidak perlu bakar uang iklan — cukup perluas toko!</div>
      </div>
    </div>

    <div class="analogy">
      <span class="analogy-badge">Analogi Sederhana</span>
      <p>Melihat omzet naik 16% saja itu seperti melihat <strong>isi dompet menebal tanpa sadar ada lubang kecil di bagian bawahnya</strong>. Tugas analisis data bukan cuma merayakan angka naik, tapi menambal lubangnya dan menunjukkan tempat paling cepat menambah uang.</p>
    </div>
  </div>

  <div class="ftr">
    <span>Portofolio #1 · Penjualan, Distribusi &amp; Promosi FMCG Indonesia (2024–2025)</span>
    <span>Slide 1 dari 4 · Mudah Dipahami Tanpa Istilah Rumit</span>
  </div>
</section>

<!-- SLIDE 2: 3 TEMUAN MENGEJUTKAN -->
<section class="slide">
  <div class="hdr">
    <div class="hdr-l">
      <div class="hdr-bar"></div>
      <div>
        <div class="hdr-kicker">Akar Masalah di Lapangan · Disajikan Secara Visual Sederhana</div>
        <div class="hdr-title">3 Temuan Mengejutkan yang Tidak Terlihat di Laporan Penjualan Biasa</div>
      </div>
    </div>
    <span class="hdr-pill">SLIDE 2 / 4 · 3 TEMUAN UTAMA</span>
  </div>

  <div class="body">
    <div class="grid-3">
      <!-- Temuan 1 -->
      <div class="big-card rose">
        <div>
          <div class="bc-tag">Temuan #1 · Salah Bagi Stok</div>
          <div class="bc-h">Jawa Kebanjiran Barang, Kalimantan Kekeringan</div>
          <p class="bc-p">Karena mengejar target akhir tahun, pabrik mengirim barang berlebihan ke gudang Jawa (cukup 41–45 hari, padahal idealnya 18–21 hari). Sebaliknya, Kalimantan tinggal cukup <strong>7 hari</strong> saja!</p>
          <div class="bar-row">
            <div class="bar-item">
              <div class="bar-lbl"><span>Jawa Timur (Menumpuk!)</span><span class="bad">45 hari stok</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:92%;background:#D92D46;"></div></div>
            </div>
            <div class="bar-item">
              <div class="bar-lbl"><span>Jawa Barat (Menumpuk!)</span><span class="bad">41 hari stok</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:84%;background:#D92D46;"></div></div>
            </div>
            <div class="bar-item">
              <div class="bar-lbl"><span>Ideal Sehat (Jawa)</span><span class="good">18–21 hari</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:42%;background:#10B981;"></div></div>
            </div>
            <div class="bar-item">
              <div class="bar-lbl"><span>Kalimantan (Kritis Kosong!)</span><span class="bad">7 hari stok</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:15%;background:#D92D46;"></div></div>
            </div>
          </div>
        </div>
        <div class="bc-foot">Risiko: Rp173,1 Juta barang terancam kedaluwarsa di Jawa</div>
      </div>

      <!-- Temuan 2 -->
      <div class="big-card amber">
        <div>
          <div class="bc-tag">Temuan #2 · Promo Salah Sasaran</div>
          <div class="bc-h">Promo Minimarket Terlihat Ramai, Tapi Sebenarnya Rugi</div>
          <p class="bc-p">Setiap keluar biaya promo <strong>Rp1 Juta</strong>, berapa tambahan keuntungan yang benar-benar kembali ke perusahaan?</p>
          <div class="bar-row">
            <div class="bar-item">
              <div class="bar-lbl"><span>Warung &amp; Toko Tradisional</span><span class="good">Balik Rp1,72 Jt ✓</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:92%;background:#10B981;"></div></div>
            </div>
            <div class="bar-item">
              <div class="bar-lbl"><span>Toko Online (E-Commerce)</span><span class="good">Balik Rp1,55 Jt ✓</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:82%;background:#0D9488;"></div></div>
            </div>
            <div class="bar-item">
              <div class="bar-lbl"><span>Minimarket (Diskon 27%!)</span><span class="bad">Cuma balik Rp380 rb ✗</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:22%;background:#D92D46;"></div></div>
            </div>
          </div>
        </div>
        <div class="bc-foot">Rugi bersih Rp215,1 Juta karena potongan harga terlalu besar</div>
      </div>

      <!-- Temuan 3 -->
      <div class="big-card emerald">
        <div>
          <div class="bc-tag">Temuan #3 · Peluang &amp; Salah Paham</div>
          <div class="bc-h">Sumatera–Sulawesi Laris Manis, &amp; April Tidak Benar-Benar Sepi</div>
          <div class="vs-box">
            <div class="vs-row"><span>Daya tarik produk di Sumatera &amp; Sulawesi</span><span class="good">~1 dari 3 pembeli</span></div>
            <div class="vs-row"><span>Toko besar yang sudah jual produk kita</span><span class="bad">Baru ~51%</span></div>
            <div class="vs-row"><span>Target ekspansi toko (ke 70%)</span><span class="good">+Rp4,56 M / thn</span></div>
          </div>
          <p class="bc-p" style="margin-top:14px;"><strong>Bonus Temuan Lebaran:</strong> Penjualan April 2025 tampak turun <strong>-12,9%</strong> dibanding April 2024. Padahal itu <em>ilusi kalender</em> karena Lebaran maju 10 hari ke Maret! Jika digabung Jan–Apr, penjualan justru <strong>naik +13,3%</strong>.</p>
        </div>
        <div class="bc-foot">Mencegah tim panik memberi diskon besar di bulan April</div>
      </div>
    </div>
  </div>

  <div class="ftr">
    <span>Setiap angka sudah dibersihkan dari transaksi retur (453 nota) dan dihitung ulang secara jujur</span>
    <span>Slide 2 dari 4 · 3 Temuan Utama</span>
  </div>
</section>

<!-- SLIDE 3: SOLUSI & RENCANA AKSI 90 HARI -->
<section class="slide">
  <div class="hdr">
    <div class="hdr-l">
      <div class="hdr-bar"></div>
      <div>
        <div class="hdr-kicker">Rencana Aksi 90 Hari · Sederhana, Terukur &amp; Tanpa Tambah Anggaran</div>
        <div class="hdr-title">3 Langkah Praktis untuk Menambal Kebocoran &amp; Menambah Omzet</div>
      </div>
    </div>
    <span class="hdr-pill">SLIDE 3 / 4 · SOLUSI NYATA</span>
  </div>

  <div class="body">
    <div class="grid-3">
      <div class="big-card">
        <div>
          <div class="step-num">1</div>
          <div class="bc-tag">Bulan 1 (Hari 1–30) · Bereskan Gudang</div>
          <div class="bc-h">Rem Pengiriman ke Jawa, Kirim Cepat ke Kalimantan</div>
          <ul class="bullet-clean">
            <li><strong>Tahan kirim barang baru</strong> ke gudang Jawa Timur &amp; Jawa Barat selama 30 hari sampai stok turun ke level aman (18–21 hari).</li>
            <li><strong>Alihkan stok segar ke Kalimantan</strong> agar toko tidak kehabisan barang saat kapal laut butuh waktu kirim lebih lama.</li>
            <li><strong>Ubah bonus tim sales:</strong> dinilai dari barang yang <em>benar-benar dibeli toko</em>, bukan yang ditumpuk di gudang distributor.</li>
          </ul>
        </div>
        <div class="bc-foot">Hasil: Selamatkan Rp173,1 Juta barang hampir kedaluwarsa</div>
      </div>

      <div class="big-card emerald">
        <div>
          <div class="step-num">2</div>
          <div class="bc-tag">Bulan 2 (Hari 15–60) · Perbaiki Promo</div>
          <div class="bc-h">Stop Diskon Rugi di Minimarket, Ganti ke Paket Hemat</div>
          <ul class="bullet-clean">
            <li><strong>Hentikan diskon tunggal 27%</strong> di Minimarket yang selama ini membakar uang tanpa menaikkan penjualan secara sepadan.</li>
            <li><strong>Ganti jadi Paket Bundling (Beli Produk Utama + Coba Varian Baru)</strong> saat gajian, dengan batas biaya promo maksimal 18%.</li>
            <li><strong>Pindahkan 35% dana promo</strong> ke Warung (balik 1,72×) dan Online (balik 1,55×) yang terbukti untung.</li>
          </ul>
        </div>
        <div class="bc-foot">Hasil: Tambahan laba bersih +Rp215 Juta / tahun</div>
      </div>

      <div class="big-card">
        <div>
          <div class="step-num">3</div>
          <div class="bc-tag">Bulan 3 (Hari 30–90) · Kejar Pertumbuhan</div>
          <div class="bc-h">Masuk ke Lebih Banyak Toko Besar di Sumatera &amp; Sulawesi</div>
          <ul class="bullet-clean">
            <li><strong>Buka distribusi baru</strong> di toko grosir dan minimarket besar Sumatera &amp; Sulawesi (dari 51% → 70% toko).</li>
            <li><strong>Dorong warung membeli lebih banyak jenis barang</strong> per kunjungan (paket kombinasi sachet + kemasan reguler).</li>
            <li><strong>Jaga harga jual di warung Jawa Tengah &amp; Timur</strong> agar tidak terlalu mahal dibanding pesaing lokal.</li>
          </ul>
        </div>
        <div class="bc-foot">Hasil: Potensi tambahan omzet +Rp4,56 Miliar / tahun</div>
      </div>
    </div>

    <div class="analogy">
      <span class="analogy-badge">Sebelum vs Sesudah</span>
      <p><strong>Sebelum:</strong> Tim bekerja keras tapi Rp388 Juta bocor diam-diam dan peluang luar Jawa terlewat. &nbsp;→&nbsp; <strong>Sesudah (90 Hari):</strong> Stok seimbang di seluruh Indonesia, setiap Rp1 Juta promo menghasilkan laba, dan pintu omzet baru <strong>+Rp4,56 Miliar/tahun</strong> terbuka.</p>
    </div>
  </div>

  <div class="ftr">
    <span>Seluruh langkah ini dilengkapi Dashboard Power BI interaktif untuk pemantauan mingguan otomatis</span>
    <span>Slide 3 dari 4 · Rencana Aksi 90 Hari</span>
  </div>
</section>

<!-- SLIDE 4: KAMUS BAHASA SEDERHANA & PENUTUP -->
<section class="slide">
  <div class="hdr">
    <div class="hdr-l">
      <div class="hdr-bar"></div>
      <div>
        <div class="hdr-kicker">Kamus Mini Tanpa Jargon · Panduan Cepat Untuk Audiens Non-Teknis</div>
        <div class="hdr-title">Istilah Industri FMCG yang Diterjemahkan ke Bahasa Sehari-hari</div>
      </div>
    </div>
    <span class="hdr-pill">SLIDE 4 / 4 · KAMUS &amp; KESIMPULAN</span>
  </div>

  <div class="body">
    <div class="grid-2">
      <div class="gloss-card">
        <div class="gloss-aka">Istilah di Proyek #1</div>
        <div class="gloss-term">1. Channel Stuffing &amp; P/S Ratio</div>
        <div class="gloss-desc"><strong>Artinya:</strong> Kebiasaan "memaksa" barang masuk ke gudang distributor di akhir bulan supaya target kantor terlihat tercapai, padahal barangnya belum laku dibeli warung/toko. Akibatnya gudang penuh sesak dan barang menua.</div>
      </div>

      <div class="gloss-card">
        <div class="gloss-aka">Istilah di Proyek #1</div>
        <div class="gloss-term">2. DOH (Days on Hand) &amp; SLOB</div>
        <div class="gloss-desc"><strong>Artinya:</strong> <em>DOH</em> adalah "stok di gudang cukup untuk berapa hari jualan". Jika terlalu tinggi (&gt;35 hari), barang jadi tua dan terancam kedaluwarsa (disebut <em>SLOB</em>). Jika terlalu rendah (&lt;10 hari), toko jadi kosong (<em>Out-of-Stock</em>).</div>
      </div>

      <div class="gloss-card">
        <div class="gloss-aka">Istilah di Proyek #1</div>
        <div class="gloss-term">3. Promo ROI (Balik Modal Promosi)</div>
        <div class="gloss-desc"><strong>Artinya:</strong> Ukuran apakah diskon benar-benar untung. Jika ROI = <strong>1,72×</strong>, setiap keluar Rp1 juta biaya promo menghasilkan tambahan laba Rp1,72 juta (untung!). Jika ROI = <strong>0,38×</strong>, hanya balik Rp380 ribu (rugi!).</div>
      </div>

      <div class="gloss-card">
        <div class="gloss-aka">Istilah di Proyek #1</div>
        <div class="gloss-term">4. Weighted Distribution (WD) &amp; Share in Handlers (SIH)</div>
        <div class="gloss-desc"><strong>Artinya:</strong> <em>WD</em> = seberapa banyak <strong>toko besar</strong> yang sudah menjual produk kita. <em>SIH</em> = seberapa laris produk kita <strong>di dalam toko yang sudah menjualnya</strong>. Laris di dalam toko tapi tokonya masih sedikit = peluang ekspansi termudah!</div>
      </div>
    </div>

    <div class="analogy">
      <span class="analogy-badge">Kesimpulan 1 Kalimat</span>
      <p>Proyek ini membuktikan bagaimana seorang Data Analyst membantu manajemen melihat <strong>di mana uang perusahaan bocor, kenapa itu terjadi di lapangan, dan langkah apa yang paling cepat menambah keuntungan secara nyata</strong>.</p>
    </div>
  </div>

  <div class="ftr">
    <span>Portofolio #1 · Siap Dipresentasikan ke HR, Direksi Bisnis, maupun Audiens Umum</span>
    <span>Slide 4 dari 4 · Selesai</span>
  </div>
</section>
</body>
</html>
"""


def main() -> None:
    html_path = DECK_DIR / "presentasi_nonteknis_p1.html"
    pdf_path = DECK_DIR / "PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf"
    html_path.write_text(build_html(), encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        ovs = page.evaluate("""() => Array.from(document.querySelectorAll('.slide')).map((s, i) => ({slide: i+1, ox: s.scrollWidth-s.clientWidth, oy: s.scrollHeight-s.clientHeight}))""")
        for o in ovs:
            print(f"[NT-P1 Slide {o['slide']}] ox={o['ox']} oy={o['oy']}")
            if o["ox"] > 0 or o["oy"] > 0:
                raise RuntimeError(f"Overflow NT-P1 slide {o['slide']}: {o}")
        slides = page.locator(".slide")
        for i in range(slides.count()):
            slides.nth(i).screenshot(path=str(PREV_DIR / f"slide_{i+1:02d}.png"))
        page.pdf(path=str(pdf_path), width="1600px", height="900px", print_background=True, margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"})
        browser.close()

    r = PdfReader(str(pdf_path))
    box = r.pages[0].mediabox
    chars = sum(len((pg.extract_text() or "").strip()) for pg in r.pages)
    print(f"[PDF NT-P1] {pdf_path.name} | {len(r.pages)}p | {float(box.width):.1f}x{float(box.height):.1f}pt | chars={chars}")


if __name__ == "__main__":
    main()

# 01 - Ringkasan Proyek

## Latar Belakang
Perusahaan memiliki banyak IT equipment (laptop, PC, monitor, printer, router, HP, dll) yang tersebar ke berbagai karyawan. Pengelolaan manual (spreadsheet) menimbulkan masalah: data tidak terpusat, riwayat mutasi tidak rapi, jadwal maintenance terlewat, warranty habis tanpa disadari, depresiasi dihitung manual, dan audit fisik lambat.

## Tujuan
1. Single source of truth untuk seluruh IT asset.
2. Mempercepat assign/return aset dengan approval jelas.
3. Notifikasi otomatis sebelum warranty habis (H-30 & H-7).
4. Otomasi perhitungan depresiasi (disederhanakan karena modul `account_asset` tidak tersedia di sistem).
5. Audit fisik berkala dengan checklist digital.
6. Dashboard kondisi aset real-time.

## Ruang Lingkup yang Diimplementasikan
- ✅ Master data aset + kategori custom
- ✅ Kode aset unik auto-generated (`IT-AST-0001`)
- ✅ Assign/Return aset ke karyawan
- ✅ Riwayat peminjaman (One2many + chatter)
- ✅ Laporan kerusakan (Damage Report) → auto buat Maintenance Request
- ✅ Warranty tracking + cron reminder H-30 & H-7
- ✅ Audit aset dengan checklist per aset
- ✅ Disposal dengan alur approval
- ✅ Dashboard pivot & graph
- ⚠️ QR Code: field `qr_code` berisi kode aset; generate gambar QR & cetak label belum diimplementasikan (perlu library `python-qrcode`).
- ⚠️ Depresiasi: integrasi `account.asset` (Enterprise/`account_asset`) dilepas karena modul tidak tersedia; disiapkan sebagai fase lanjutan.

## Out of Scope (sesuai PRD)
- Integrasi procurement multi-vendor otomatis
- Modul leasing/sewa aset
- Aplikasi mobile native (pakai Odoo mobile + barcode scanner bawaan)
- Integrasi helpdesk eksternal (fase 2)

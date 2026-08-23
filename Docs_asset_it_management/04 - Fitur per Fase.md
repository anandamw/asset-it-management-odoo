# 04 - Fitur per Fase

## Fase 1 — Master Data, Assign/Return, Riwayat ✅
- Model `it.asset`, `it.asset.category`, `it.asset.assignment`.
- Kode aset auto-generate via `ir.sequence` (`IT-AST-0001`, dst).
- Validasi: aset hanya bisa di-assign saat `in_stock`.
- Riwayat lengkap per aset (tab Assignments) + chatter `mail.thread` untuk jejak perubahan status (NFR-04).
- Views: list, form (dengan statusbar), menu.

## Fase 2 — Maintenance, Damage Report, Warranty ✅
- Extend `maintenance.request` dengan `it_asset_id`.
- Damage Report (`it.asset.damage.report`): karyawan lapor kerusakan → klik **Submit to Maintenance** → otomatis buat Maintenance Request korektif + status aset jadi `maintenance`.
- Warranty tracking: field `warranty_start`/`warranty_end`.
- Cron harian `ir_cron_warranty_reminder` → chatter notification H-30 & H-7 (NFR-06: tanpa layanan pihak ketiga).

## Fase 3 — Depreciation & Dashboard ⚠️ (sebagian)
- Dashboard: pivot (kategori × status) + graph pie status aset, bisa difilter (FR-27).
- Depresiasi: **integrasi `account.asset` dilepas** — modul `account_asset` tidak tersedia pada instalasi ini (jawaban Open Question PRD Bab 10). Field `currency_id` tetap ada; struktur kode integrasi disiapkan (dikomentari) di `models/account_asset.py` dan form "Accounting" (invisible) untuk diaktifkan bila modul Accounting dipasang.

## Fase 4 — Audit & Disposal ✅
- Audit: sesi audit berkala + checklist per aset (found?, lokasi aktual, kondisi aktual, catatan) — mendukung FR-23/24/25 (scan QR menyusul saat QR image selesai).
- Disposal: alur approval 3 langkah (Submit → Approve → Dispose), wajib isi alasan; status aset akhir `disposed` (FR-28).

## Catatan QR Code (FR-04/05/06)
- `qr_code` saat ini menyimpan string kode aset.
- Untuk QR image + label cetak: install `python-qrcode` di environment Python Odoo, tambahkan `fields.Binary` computed yang render QR dari `code`, lalu buat QWeb report label. Belum diimplementasikan.

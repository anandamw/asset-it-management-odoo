# 08 - Panduan Penggunaan

## 1. Setup Awal
1. **IT Assets → Configuration → Asset Categories** → buat kategori: Laptop, PC, Monitor, Printer, Router, HP, dll (isi `Code` untuk prefix, mis. `LP`).
2. Pastikan data **Employees** (modul HR) dan **Contacts** (vendor) sudah ada.

## 2. Menambah Aset Baru
1. **IT Assets → Assets → All Assets → New**.
2. Isi: Nama, Kategori, Brand, Model, Serial Number, lokasi.
3. Tab *Purchase & Warranty*: tanggal beli, harga, vendor, masa garansi.
4. Save → kode aset otomatis (`IT-AST-0001`), status awal **In Stock**.

## 3. Assign Aset ke Karyawan
1. **IT Assets → Assets → Assignments → New**.
2. Pilih Aset (hanya yang In Stock yang valid) & Karyawan, isi tanggal.
3. Klik **Assign** → status jadi **Active**, status aset → **Assigned**, kondisi serah terima tercatat otomatis.
4. Riwayat kepemilikan terlihat di tab *Assignments* pada form aset.

## 4. Return Aset
1. Buka assignment berstatus Active.
2. Isi **Condition on Return** (wajib).
3. Klik **Return** → status aset kembali **In Stock** (siap di-assign ulang).

## 5. Lapor Kerusakan (Damage Report)
1. **IT Assets → Maintenance → Damage Reports → New**.
2. Pilih aset, pelapor, deskripsikan kerusakan → Save.
3. Klik **Submit to Maintenance** → otomatis terbuat Maintenance Request (corrective), status aset → **In Maintenance**.
4. Setelah diperbaiki, klik **Mark Resolved** → status aset kembali **In Stock**.

## 6. Audit Fisik Aset
1. **IT Assets → Operations → Audits → New**.
2. Isi tanggal & auditor, tambahkan baris aset yang akan dicek (kolom expected menampilkan data sistem).
3. Klik **Start Audit**.
4. Isi hasil per baris: *Found?*, lokasi aktual, kondisi aktual, catatan temuan.
5. Klik **Mark Done** bila selesai.

## 7. Disposal (Penghapusan Aset)
1. **IT Assets → Operations → Disposals → New**.
2. Pilih aset + tanggal, isi **Reason** → Save → **Submit**.
3. Atasan/manager klik **Approve**.
4. Klik **Dispose Asset** → status aset menjadi **Disposed** dan tidak bisa di-assign lagi.

## 8. Notifikasi Warranty
- Cron harian memeriksa aset dengan `warranty_end` = H+30 dan H+7, lalu mengirim catatan ke chatter aset (terlihat di form & bisa memicu activity/email sesuai konfigurasi mail).

## 9. Dashboard
- **IT Assets → Dashboard**: pivot Kategori × Status + pie chart status; gunakan filter/group by untuk memfilter per lokasi/kategori/departemen.

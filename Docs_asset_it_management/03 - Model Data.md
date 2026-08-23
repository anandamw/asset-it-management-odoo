# 03 - Model Data

## 1. `it.asset` — Master Aset IT
| Field | Tipe | Keterangan |
|---|---|---|
| `name` | Char | Nama aset (tracking) |
| `code` | Char | Kode unik auto `IT-AST-XXXX` (readonly) |
| `category_id` | M2o → `it.asset.category` | Kategori (required, tracking) |
| `brand`, `model_name`, `serial_number` | Char | Spesifikasi |
| `purchase_date`, `purchase_price`, `vendor_id` | Date/Float/M2o | Data pengadaan |
| `warranty_start`, `warranty_end` | Date | Periode garansi (tracking) |
| `condition` | Selection | new / good / fair / poor / broken |
| `status` | Selection | in_stock / assigned / maintenance / disposed (tracking) |
| `location` | Char | Lokasi fisik |
| `qr_code` | Char | Berisi kode aset (placeholder QR) |
| `current_employee_id` | M2o → `hr.employee` | Compute dari assignment aktif (store) |
| `assignment_ids` | O2m → `it.asset.assignment` | Riwayat kepemilikan |
| `currency_id` | M2o | Default currency company |

**Inherit:** `mail.thread`, `mail.activity.mixin` (chatter + aktivitas).

### Method penting
- `create` (`@api.model_create_multi`): generate `code` via sequence, isi `qr_code`.
- `_cron_warranty_reminder`: dipanggil cron harian; posting pesan chatter untuk aset yang warranty-nya berakhir H-30 dan H-7.

## 2. `it.asset.category` — Kategori
`name` (required), `code`, `active`, `description`.

## 3. `it.asset.assignment` — Assign/Return
| Field | Keterangan |
|---|---|
| `name` | Sequence `IT-ASN-XXXX` |
| `asset_id`, `employee_id` | Aset & karyawan |
| `assign_date`, `return_date` | Tanggal serah terima |
| `state` | draft → active → returned |
| `condition_on_assign` | Otomatis diisi dari kondisi aset saat assign |
| `condition_on_return` | Wajib diisi saat return (required saat state active) |

**Aturan bisnis:**
- `action_assign`: hanya aset `in_stock` boleh di-assign (ValidationError jika tidak). Status aset → `assigned`.
- `action_return`: status aset → `in_stock`, kondisi aset diperbarui dari kondisi return.

## 4. `it.asset.damage.report` — Laporan Kerusakan
- `name`: sequence `IT-DR-XXXX`.
- `asset_id`, `employee_id` (default user login → employee), `report_date`, `description`.
- `state`: draft → submitted → in_progress → resolved.
- `action_submit`: **otomatis membuat** `maintenance.request` tipe `corrective` dengan `it_asset_id`, lalu status aset → `maintenance`.
- `action_resolve`: status aset kembali → `in_stock`.

## 5. `maintenance.request` (Extend)
- Field tambahan: `it_asset_id` (M2o → `it.asset`).

## 6. `it.asset.audit` + `it.asset.audit.line` — Audit Fisik
- Header: `name` (`IT-AUD-XXXX`), `audit_date`, `auditor_id` (default user), `state` (draft/in_progress/done/cancel).
- Line: `asset_id`, `expected_location` (related), `expected_employee_id` (related), `is_found`, `actual_location`, `condition` (kondisi aktual), `notes`.
- Alur: Draft → **Start Audit** → In Progress → **Mark Done** → Done.

## 7. `it.asset.disposal` — Penghapusan Aset
- `name` (`IT-DIS-XXXX`), `asset_id`, `date`, `reason` (required).
- `state`: draft → submitted → approved → done / cancel.
- `action_dispose`: status aset → `disposed`. (Catatan write-off akuntansi dinonaktifkan sementara karena `account.asset` tidak tersedia.)

## 8. `account.asset` (Extend — DINONAKTIFKAN)
- Kode `it_asset_id` & `net_book_value` dikomentari karena modul `account_asset` tidak ada di instalasi Odoo 19 ini (modul Enterprise/terpisah).

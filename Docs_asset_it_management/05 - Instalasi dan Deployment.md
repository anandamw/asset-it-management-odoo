# 05 - Instalasi dan Deployment

## Environment
- Odoo 19.0 (installer Windows), terinstall di `C:\Program Files\Odoo 19.0.20260823`.
- Windows service name: `odoo-server-19.0`.
- Database berjalan di `localhost:8069`.

## Langkah Deploy
1. **Copy modul** ke folder addons:
   ```powershell
   Copy-Item -Path "C:\laragon\www\oddo\asset_it_management" `
             -Destination "C:\Program Files\Odoo 19.0.20260823\server\addons" `
             -Recurse -Force
   ```
2. **Restart service** (wajib setelah mengubah file .py):
   ```powershell
   Restart-Service -Name "odoo-server-19.0"
   ```
3. Di browser `http://localhost:8069`:
   - Settings → **Activate the developer mode**.
   - Apps → **Update Apps List** → Update.
   - Cari "Asset & IT" → **Install/Activate**.
4. Setelah terinstall, menu **IT Assets** muncul di launcher (grid kiri atas).

## Update Setelah Perubahan Kode
- Perubahan **XML/CSV**: cukup **Upgrade** modul dari Apps (atau `-u asset_it_management` dari CLI).
- Perubahan **Python (.py)**: **restart service** dulu, lalu upgrade modul bila ada perubahan struktur field/view.
- Jika perubahan Python tidak terbaca (error lama muncul terus): matikan service, hapus folder `models\__pycache__`, hidupkan lagi (lihat [[07 - Troubleshooting]]).

## Catatan Instalasi Awal yang Terjadi
- Error dependensi `account_asset` → dependensi dilepas dari manifest.
- Error field `numbercall` pada `ir.cron` → field dihapus dari `cron_data.xml` (Odoo 19 menghapus field tersebut).
- Error view `tree` → diganti `list` (Odoo 19).
- Error `attrs`/`states` → diganti ekspresi Python langsung (`invisible=`, `readonly=`, `required=`).

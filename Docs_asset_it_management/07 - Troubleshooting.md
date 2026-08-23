# 07 - Troubleshooting

## Error 1: "depends on module account_asset"
```
You try to install module "asset_it_management" that depends on module "account_asset".
But the latter module is not available in your system.
```
**Sebab:** modul `account_asset` (Enterprise) tidak ada.
**Solusi:** hapus dari `depends` di `__manifest__.py`, komentari kode terkait, **Update Apps List**, lalu install ulang. Odoo membaca manifest lama dari cache DB sampai Update Apps List dijalankan.

## Error 2: Invalid field 'numbercall' in 'ir.cron'
**Sebab:** Odoo 19 menghapus field `numbercall`.
**Solusi:** hapus baris `<field name="numbercall"/>` dari `data/cron_data.xml`.

## Error 3: Invalid view type: 'tree'
**Sebab:** Odoo 19 hanya menerima `list` (bukan `tree`).
**Solusi:** ganti semua tag/atribut `tree` → `list` di seluruh file views.

## Error 4: "attrs" and "states" are no longer used
**Sebab:** Odoo 17+ menghapus `attrs`/`states`.
**Solusi:** konversi ke ekspresi Python: `invisible="state != 'draft'"`, `readonly="..."`, `required="..."`.

## Error 5: 'list' object has no attribute 'get' pada create()
**Sebab:** campuran gaya `create` lama (`@api.model`, single dict) dengan pemanggilan multi Odoo 19, diperparah cache `.pyc` yang terkunci Windows sehingga kode lama terus dieksekusi walau file sudah diubah.
**Solusi:**
1. Tulis ulang semua `create` memakai `@api.model_create_multi`.
2. Stop service → hapus `models\__pycache__` → start service.
3. Upgrade modul dari Apps.

## Error 6: 404 KeyError '<teks bebas>' (mis. 'PC', 'Perry Solis')
**Sebab:** bukan bug modul — pengguna mengetik nilai baru di field Many2one lalu Odoo mencoba quick-create; pada build ini memicu request aneh ke "model" bernama teks tersebut.
**Solusi:** buat data master dulu (Category di Configuration, Employee di menu Employees, Vendor di Contacts), lalu **pilih dari dropdown**, jangan ketik sembarangan + Enter.

## Error 7: Perubahan .py tidak berefek
**Gejala:** traceback masih menunjukkan baris kode lama.
**Solusi:** restart service **setelah** stop penuh; bila tetap, hapus `__pycache__` saat service mati:
```powershell
Stop-Service odoo-server-19.0
Remove-Item "C:\Program Files\Odoo 19.0.20260823\server\addons\asset_it_management\models\__pycache__" -Recurse -Force
Start-Service odoo-server-19.0
```
(Access denied saat hapus = masih ada worker yang hidup; tunggu/stop ulang.)

## Lain-lain
- **Tombol Upgrade selalu ada** di halaman Apps — normal, bukan indikator ada update.
- **Chatter di samping form** saat layar lebar — perilaku UI standar Odoo 17+.

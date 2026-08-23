# 09 - Repository Git

## Repo
- URL: https://github.com/anandamw/asset-it-management-odoo
- Akun: `anandamw` (GitHub CLI `gh` sudah login via keyring)
- Branch default: `master`
- Remote: `origin`

## Riwayat Pembuatan
```powershell
cd C:\laragon\www\oddo\asset_it_management
git init
# .gitignore: __pycache__/, *.pyc, *.pyo, *.zip, .DS_Store
git add .
git commit -m "Initial commit: IT Asset Management Module for Odoo"
gh repo create asset-it-management-odoo --public --source=. --remote=origin --push
```

## Isi Commit Awal
- 32 file: models, views, security, data, static placeholder, .obsidian vault config.
- Folder `Docs_asset_it_management/` ikut ter-commit (dokumentasi ini).

## Alur Kerja Selanjutnya (usulan)
1. Edit kode di `C:\laragon\www\oddo\asset_it_management` (working copy).
2. Deploy ke `C:\Program Files\Odoo 19.0.20260823\server\addons` (copy) + restart service.
3. Uji di Odoo.
4. Commit & push:
```powershell
git add .
git commit -m "feat: ..."
git push origin master
```

## TODO Berikutnya
- [ ] Ganti `static/description/icon.png` dengan ikon asli (128×128).
- [ ] QR Code image (python-qrcode) + report label cetak.
- [ ] Security groups per role (IT Admin, Employee, Technician, Auditor, Finance) + record rules.
- [ ] Integrasi `account.asset` bila modul Accounting/Enterprise aktif.
- [ ] Maintenance preventif terjadwal (interval per kategori).
- [ ] Naikkan versi manifest tiap rilis (1.1, 1.2, ...) agar tombol Upgrade bermakna.

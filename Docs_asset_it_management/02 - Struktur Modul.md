# 02 - Struktur Modul

```
asset_it_management/
├── __init__.py                  # Import package models
├── __manifest__.py              # Manifest modul (dependensi, data files)
├── .gitignore                   # Abaikan __pycache__, *.pyc, *.zip
├── data/
│   ├── __init__.py
│   ├── sequence_data.xml        # Sequence: IT-AST-, IT-ASN-, IT-DR-, IT-AUD-, IT-DIS-
│   └── cron_data.xml            # Cron harian: warranty reminder (tanpa field numbercall)
├── models/
│   ├── __init__.py
│   ├── it_asset.py              # Master aset + cron warranty reminder
│   ├── it_asset_category.py     # Kategori aset
│   ├── it_asset_assignment.py   # Transaksi assign/return
│   ├── it_asset_damage_report.py# Laporan kerusakan karyawan
│   ├── maintenance_request.py   # Extend maintenance.request (field it_asset_id)
│   ├── it_asset_audit.py        # Sesi audit + audit line (checklist)
│   ├── it_asset_disposal.py     # Pengajuan disposal + approval
│   └── account_asset.py         # (Dinonaktifkan) extend account.asset
├── security/
│   ├── __init__.py
│   └── ir.model.access.csv      # Access rights full CRUD (sementara tanpa group khusus)
├── static/
│   ├── __init__.py
│   └── description/
│       └── icon.png             # Placeholder (perlu diganti ikon asli 128x128)
├── views/
│   ├── __init__.py
│   ├── it_asset_views.xml       # List/form/action aset
│   ├── it_asset_category_views.xml
│   ├── it_asset_assignment_views.xml
│   ├── it_asset_damage_report_views.xml
│   ├── it_asset_audit_disposal_views.xml
│   ├── it_asset_dashboard_views.xml   # Pivot + graph pie
│   └── menu_views.xml           # Menu root "IT Assets" + submenu
└── Docs_asset_it_management/    # Vault Obsidian (dokumentasi ini)
```

## Menu Utama
- **Dashboard** (pivot/graph)
- **Assets** → All Assets, Assignments
- **Maintenance** → Damage Reports
- **Operations** → Audits, Disposals
- **Configuration** → Asset Categories

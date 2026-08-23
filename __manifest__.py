{
    "name": "Asset & IT Equipment Management",
    "version": "1.0",
    "category": "Human Resources",
    "summary": "Manage IT Assets, assignments, and maintenance",
    "description": """
        IT Asset Management Module.
        Features:
        - Asset Master Data & Categories
        - Employee Assignments
        - Maintenance & Warranty Tracking
        - QR Code generation
    """,
    "author": "Your Company",
    "depends": ['base', 'hr', 'maintenance', 'mail'],
    "data": [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/cron_data.xml',
        'views/it_asset_views.xml',
        'views/it_asset_category_views.xml',
        'views/it_asset_assignment_views.xml',
        'views/it_asset_damage_report_views.xml',
        'views/it_asset_audit_disposal_views.xml',
        'views/it_asset_dashboard_views.xml',
        'views/menu_views.xml',
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
{
    'name': 'Inventory Low Stock Alert',
    'version': '1.0',
    'summary': 'Report for products below minimum stock level',
    'description': 'Generates a report of products where available quantity is less than the defined minimum stock threshold.',
    'category': 'Inventory',
    'author': 'Anjali',
    "depends": ["stock",],
    "data": [
        "security/ir.model.access.csv",
        'views/low_stock_alert_view.xml',
    ],
    "license": "LGPL-3",
    "installable": True,
    "auto_install": False,
    "application": False,

}
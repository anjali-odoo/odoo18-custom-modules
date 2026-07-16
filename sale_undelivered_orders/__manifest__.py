{
    'name': 'Undelivered Sale Orders',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'List of Sale Orders pending delivery',
    'depends': ['sale', 'stock'],
    'data': [
        'security/undelivered_orders_security.xml',
        'security/ir.model.access.csv',
        'views/sale_undelivered_orders_views.xml',
    ],

    'installable': True,
    'application': False,
}

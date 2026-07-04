{
    'name': 'Sale Quotation Revision',
    'version': '1.0',
    'summary': 'Track and manage quotation revisions with smart button and revision history.',
    'description': """
    This module extends the Sales app to allow tracking of quotation revisions.
    - Adds a new model `sale.order.revision.line` to store revision details.
    - Links revisions to Sale Orders with One2many relation.
    - Provides a smart button showing revision count on Sale Orders.
    - Adds a Revisions tab to view and manage revision lines.
    """,
    'author': 'Anjali',
    "depends": ["sale_management",],

    "data": [
        "security/ir.model.access.csv",
        "views/sale_oder_view.xml",
        'wizard/sale_revision_confirm_wizard.xml'
    ],
    "license": "LGPL-3",
    "installable": True,
    "auto_install": False,
    "application": False,

}
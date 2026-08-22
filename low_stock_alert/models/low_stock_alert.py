from odoo import models, fields

class LowStockReport(models.Model):
    _name = 'low.stock.report'
    _description = 'Low Stock Report'
    _auto = False

    id = fields.Integer('ID', readonly=True)   # required for Odoo
    product_id = fields.Many2one('product.product', 'Product',)
    qty_available = fields.Float('Quantity Available', readonly=True)
    min_qty  = fields.Float('Minimum Quantity', readonly=True)

    def init(self):
        self._cr.execute("DROP VIEW IF EXISTS low_stock_report CASCADE")
        self._cr.execute("""
            CREATE OR REPLACE VIEW low_stock_report AS (
                SELECT
                    swo.id AS id,                  -- use reordering rule id
                    swo.product_id AS product_id,
                    sq.quantity AS qty_available,
                    swo.product_min_qty AS min_qty
                FROM stock_warehouse_orderpoint swo
                LEFT JOIN stock_quant sq ON sq.product_id = swo.product_id
            )
        """)


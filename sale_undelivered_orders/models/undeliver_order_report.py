from odoo import api, fields, models, exceptions

class UndeliveredOrdersReport(models.Model):
    _name = 'undelivered.orders.report'
    _description = 'Sale Order Report'
    _auto = False

    id = fields.Integer('ID', readonly=True)
    name = fields.Char('Name', readonly=True)
    partner_id = fields.Many2one('res.partner','Customer', readonly=True)
    date_order = fields.Date('Date Order', readonly=True)
    product_template_id = fields.Many2one('product.template','Product Template', readonly=True)
    product_description = fields.Char('Product Description', readonly=True)
    uom_id = fields.Many2one('uom.uom','Unit of Measure', readonly=True)
    deliver_qty = fields.Float('Delivery Qty', readonly=True)
    invoice_qty = fields.Float('Invoice Qty', readonly=True)
    price_unit = fields.Float('Price Unit', readonly=True)
    price_subtotal = fields.Float('Price Subtotal', readonly=True)
    ordered_qty = fields.Float('Ordered Qty', readonly=True)
    undelivered_qty = fields.Float('Undelivered Qty', readonly=True)


    def init(self):
        self._cr.execute("DROP VIEW IF EXISTS undelivered_orders_report CASCADE")
        self._cr.execute("""
            CREATE OR REPLACE VIEW undelivered_orders_report AS (
                SELECT
                    sol.id AS id,
                    so.name AS name,
                    so.partner_id AS partner_id,
                    so.date_order AS date_order,
                    pt.id AS product_template_id,
                    sol.name AS product_description,
                    uom.id AS uom_id,
                    sol.qty_delivered AS deliver_qty,
                    sol.qty_invoiced AS invoice_qty,
                    sol.price_unit AS price_unit,
                    sol.price_subtotal AS price_subtotal,
                    sol.product_uom_qty AS ordered_qty,
                    (sol.product_uom_qty - sol.qty_delivered) AS undelivered_qty
                    FROM sale_order_line sol
                JOIN sale_order so ON sol.order_id = so.id
                JOIN product_product pp ON sol.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                JOIN uom_uom uom ON sol.product_uom = uom.id
                WHERE so.state = 'sale' 
                                  AND (sol.product_uom_qty - sol.qty_delivered) > 0 
            )
        """)

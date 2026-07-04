from odoo import models, fields



from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = "sale.order"

    revision_line_ids = fields.One2many(
        'sale.order.revision.line',
        'sale_order_id',
        string="Revisions"
    )

    revision_count = fields.Integer(
        string="Revision",
        compute="_compute_revision_count"
    )

    @api.depends('revision_line_ids')
    def _compute_revision_count(self):
        for order in self:
            order.revision_count = len(order.revision_line_ids)


    def action_view_revisions(self):
        return {
            'name': 'Revisions',
            'type': 'ir.actions.act_window',
            'res_model': 'sale.quotation.confirm.wizard',
            'view_mode': 'form',
            'target': 'new',
            'domain': [('sale_order_id', '=', self.id)],
            'context': {'default_sale_order_id': self.id},
        }

    @api.depends('revision_line_ids')
    def _compute_revision_count(self):
        for order in self:
            order.revision_count = len(order.revision_line_ids)


    def action_revise_quotation(self):
        self.env['sale.order.revision.line'].create({
            'sale_order_id': self.id,
            'note': "hello",
            'revision_date': fields.Date.today(),
        })
        print("action_revise_quotation")


class SaleOrderRevisionLine(models.Model):
    _name = "sale.order.revision.line"   # <-- underscore is required
    _description = "Sale Order Revision Line"

    revision_date = fields.Date(string="Revision Date")
    sale_order_id = fields.Many2one(
        'sale.order',
        string="Sale Order",
        ondelete="cascade"
    )
    note = fields.Char(string="Notes")

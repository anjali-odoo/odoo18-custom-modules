from odoo import api, fields, models, tools


class SalesRevisionConfirmWizard(models.TransientModel):
    _name = 'sale.quotation.confirm.wizard'
    _description = 'Sales Revision Confirm Wizard'
    _order = 'date desc'

    date = fields.Date('Date of Confirmation')
    note=fields.Char('Note')
    sale_order_id = fields.Many2one('sale.order', 'Sale Order')


    def action_cancel_revision(self):
        print('Cancelling Revision Confirm Wizard')


    def action_confirm_revision(self):
        print('Confirming Revision Confirm Wizard')
        self.env['sale.order.revision.line'].create({
            'sale_order_id': self.sale_order_id.id,
            'note':self.note,
            'revision_date':self.date,
        })
        print('Confirming Revision Confirm Wizard')

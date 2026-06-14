from odoo import fields, models
class AccountPaymentMethodLine(models.Model):
    _inherit = 'account.payment.method.line'

    outstanding_account_id = fields.Many2one(
        'account.account',
        string='Outstanding Receipt Account'
    )
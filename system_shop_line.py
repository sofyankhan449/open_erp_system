from odoo import fields, models,api
class SystemShopLine(models.Model):
    _name = "system.shop.line"
    _description = "System Shop Line"


    shop_id = fields.Many2one('system.shop', string='Shop')
    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(string='Quantity')
    unit_price = fields.Float(string='Unit Price')
    total_price = fields.Float(string='Total Amount',compute='_compute_total_price',store=True)


    @api.depends( 'unit_price', 'total_price')
    def _compute_total_price(self):
        for line in self:
            line.total_price = line.quantity * line.unit_price
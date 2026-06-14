from odoo import fields, models
class SystemShop(models.Model):
    _name = 'system.shop'
    _description =  'System Shop'


    name = fields.Char(string="Shop Name")
    mobile_no = fields.Char(string='Mobile No')
    college_no = fields.Char(string='College No')
    active = fields.Boolean(string='Active', default=True)
    father_name = fields.Char(string='Father Name')
    # odoo_version = fields.Char('odoo Version')
    # new fields
    title = fields.Char(string='Title')
    author = fields.Char(string='Author')
    publication_date = fields.Date(string='Publication Date')
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string="Gender")
    shop_line_ids = fields.One2many('system.shop.line',inverse_name='shop_id', string="System Shops")
    # product_ids = fields.One2many('product.type',reversed ='system_id', string='Product Type')

    book_type = fields.Selection([
        ('novel', 'Novel'),
        ('science', 'Science'),
        ('history', 'History')
    ], string="Book Type")

    image_1920 = fields.Image(string="Image")
    image_128 = fields.Image(related="image_1920", store=True)

    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Very High')], string='Priority',
        index=True)
    state = fields.Selection([('draft','Draft'),('confirmed', 'confirmed'),('cancelled', 'Cancelled')], string='State',)
    def action_confirmed(self):
        for shop in self:
            shop.state = 'confirmed'
    def action_cancelled(self):
        for shop in self:
            shop.state = 'cancelled'

    general_information = fields.Char('General Information')

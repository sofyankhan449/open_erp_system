from odoo import fields, models, api
import requests


class SalesOrder(models.Model):
    _inherit = 'sale.order'

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None):
        if not self.env.user.has_group('base.group_system'):
            domain = [('create_uid', '=', self.env.uid)] + list(domain)
        return super()._search(domain, offset=offset, limit=limit, order=order)

    def action_send_whatsapp(self):
        INSTANCE_ID = "instance180583"
        TOKEN = "yiq8utvhvv5a05fp"

        name = self.partner_id.name
        phone = self.partner_id.mobile or self.partner_id.phone

        if not phone:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {'title': 'Error', 'message': 'Phone number nahi hai!', 'type': 'danger'}
            }
        url = f"https://api.ultramsg.com/{INSTANCE_ID}/messages/chat"

        response = requests.post(url, data={
            "token": TOKEN,
            "to": phone,
            "body": f"Assalam o Alaikum {name}! Aapka order ready hai!"
        })

        if response.status_code == 200:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {'title': 'Success!', 'message': f'{name} ko WhatsApp bhej diya!', 'type': 'success'}
            }
        else:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {'title': 'Failed!', 'message': response.text, 'type': 'danger'}
            }



    # @api.model
    # def default_get(self, fields_list):
    #     """Automatically set the user who is CREATING the order as salesperson"""
    #     res = super().default_get(fields_list)
    #     if 'user_id' in fields_list:
    #         # create_uid = jo user abhi login hai aur order bana raha hai
    #         res['user_id'] = self.env.uid
    #     return res
    #
    # @api.model_create_multi
    # def create(self, vals_list):
    #     """Force salesperson = user who created the order"""
    #     for vals in vals_list:
    #         vals['user_id'] = self.env.uid
    #     return super().create(vals_list)

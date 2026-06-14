from odoo import models, api

class CustomVendorBillReport(models.AbstractModel):
    # Name ka format: report.module_name.template_id
    _name = 'report.custom_module.report_custom_journal_entry'
    _description = 'Custom Vendor Bill PDF Logic'

    @api.model
    def _get_report_values(self, docids, data=None):
        # 1. Jo bills user ne select kiye hain, unka data database se uthao
        docs = self.env['account.move'].browse(docids)

        # 2. Agar koi custom calculation karni ho (Example: Total Quantity ka sum)
        total_units = 0
        for bill in docs:
            total_units = sum(line.quantity for line in bill.invoice_line_ids)

        # 3. Yeh saara data XML template ko bhej do
        return {
            'doc_ids': docids,
            'doc_model': 'account.move',
            'docs': docs,
            'total_units': total_units,  # Ab aap isay XML mein use kar sakte hain
        }
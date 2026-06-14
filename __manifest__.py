{
    "name": "Odoo Open ERP System",
    "version": "18.0.1.0.0",
    "summary": "Extra",
    "description": """
        This module restricts the Salesperson field on Sale Orders.
        When a user creates a Sale Order, only their own user will be
        shown/selectable in the Salesperson field""",
    "author": "sufyan",
    "category": "Tools",
    "depends": ["base", "sale", "account"],
    "data": [
        'security/ir.model.access.csv',
        'views/system_view.xml',
        'views/system_shop_line.xml',
        'views/account_payment_method.xml',
        'views/account_journal.xml',
        'views/salesperson_view.xml',
        'reports/action.xml',
        'reports/custom_journal_entry_report.xml',

    ],
    "installable": True,
    "application": False,
}

from odoo import fields, models


class Users(models.Model):
    _inherit = "res.users"

    dropdown_journal_ids = fields.Many2many(
        "account.journal",
        "journal_security_journal_dropdown_users",
        "user_id",
        "journal_id",
        "Dropdown Journals",
        context={"active_test": False},
    )

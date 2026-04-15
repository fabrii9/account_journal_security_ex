from odoo import fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    journal_id = fields.Many2one(
        context={"journal_dropdown_security": True},
    )

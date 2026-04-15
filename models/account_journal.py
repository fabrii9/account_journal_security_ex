from odoo import api, fields, models
from odoo.fields import Domain


class AccountJournal(models.Model):
    _inherit = "account.journal"

    dropdown_user_ids = fields.Many2many(
        "res.users",
        "journal_security_journal_dropdown_users",
        "journal_id",
        "user_id",
        string="Visible en desplegable para",
        help="Si se eligen usuarios, solo estos podrán ver el diario en el "
        "desplegable al seleccionar un diario en facturas y pagos. "
        "Las facturas y asientos existentes seguirán siendo visibles para todos.",
        copy=False,
        context={"active_test": False},
    )

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, **kwargs):
        domain = Domain(domain)
        user = self.env.user
        if not self.with_user(user.id).env.is_superuser() and self.env.context.get("journal_dropdown_security"):
            domain += ["|", ("dropdown_user_ids", "=", False), ("dropdown_user_ids", "in", [user.id])]
        return super()._search(domain, offset, limit, order, **kwargs)

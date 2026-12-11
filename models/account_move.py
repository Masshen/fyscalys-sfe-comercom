from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"

    def _post(self, soft=True):
        # Retrouve la facture d'origine (reversed_entry_id) ; la nature DGI par défaut (RAN) est
        # désormais posée par fyscalys_sfe lui-même, pour toute origine déjà connue, quelle que
        # soit sa provenance (voir account_move_send.py, décision du 11/12/2026).
        for move in self:
            if (
                move.move_type == "out_refund"
                and move.is_return_invoice
                and move.source_sale_order_id
                and not move.reversed_entry_id
            ):
                origin = move.source_sale_order_id.invoice_ids.filtered(
                    lambda inv: inv.move_type == "out_invoice"
                    and inv.state == "posted"
                    and inv.fyscalys_state == "done"
                )
                if len(origin) == 1:
                    move.reversed_entry_id = origin
        return super()._post(soft=soft)

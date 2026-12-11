"""Vérifie que le module de liaison complète automatiquement un avoir créé par le flux de retour
marchandise de comercom_addons (facture d'origine, nature DGI), sans que comercom_addons n'ait jamais
à connaître ces deux champs, ni que son code ne soit modifié."""
from unittest.mock import patch

from odoo import fields
from odoo.tests import tagged

from odoo.addons.fyscalys_sfe.models import fyscalys_client as fc
from odoo.addons.fyscalys_sfe.tests.common import FyscalysTestCommon, fake_normalize


@tagged("post_install", "-at_install")
class TestComercomReturns(FyscalysTestCommon):

    def _confirmed_sale_with_normalized_invoice(self, qty=10, price=1000.0):
        sale = self.env["sale.order"].create({
            "partner_id": self.partner.id,
            "currency_id": self.env.company.currency_id.id,
            "stock_availability_checked": True,
            "order_line": [(0, 0, {"product_id": self.product.id, "product_uom_qty": qty, "price_unit": price})],
        })
        sale.action_confirm()
        invoice = sale._create_invoices()
        invoice.invoice_date = fields.Date.today()
        invoice.currency_id = self.env.company.currency_id
        with patch.object(fc, "normalize", fake_normalize()):
            invoice.action_post()
        self.assertEqual(invoice.fyscalys_state, "done")
        return sale, invoice

    def _comercom_return_invoice(self, sale, qty, price):
        """Reproduit ce que construit `comercom_addons.sale_order.create_credit_note_for_return_picking` :
        un avoir lié à la commande, aucun champ DGI renseigné."""
        return self.env["account.move"].create({
            "move_type": "out_refund",
            "partner_id": sale.partner_id.id,
            "invoice_date": fields.Date.today(),
            "is_return_invoice": True,
            "source_sale_order_id": sale.id,
            "invoice_line_ids": [(0, 0, {
                "product_id": self.product.id, "quantity": qty, "price_unit": price,
            })],
        })

    def test_return_credit_note_auto_completed(self):
        """Avoir comercom sur une facture normalisée : facture d'origine et nature RAN renseignées
        automatiquement, et l'avoir se normalise sans qu'un utilisateur n'ait rien à compléter."""
        sale, invoice = self._confirmed_sale_with_normalized_invoice(qty=10, price=1000.0)
        avoir = self._comercom_return_invoice(sale, qty=2, price=1000.0)
        with patch.object(fc, "normalize", fake_normalize()):
            avoir.action_post()
        self.assertEqual(avoir.reversed_entry_id, invoice)
        self.assertEqual(avoir.fyscalys_reference_type, "RAN")
        self.assertEqual(avoir.fyscalys_state, "done")

    def test_return_credit_note_against_unnormalized_origin_left_untouched(self):
        """Facture d'origine jamais envoyée à la DGI (société en mode manuel) : rien n'est renseigné
        automatiquement, l'avoir reste un avoir Odoo ordinaire, hors circuit DGI."""
        self.env.company.fyscalys_instant_normalization = False
        sale = self.env["sale.order"].create({
            "partner_id": self.partner.id,
            "currency_id": self.env.company.currency_id.id,
            "stock_availability_checked": True,
            "order_line": [(0, 0, {"product_id": self.product.id, "product_uom_qty": 10, "price_unit": 1000.0})],
        })
        sale.action_confirm()
        invoice = sale._create_invoices()
        invoice.invoice_date = fields.Date.today()
        invoice.currency_id = self.env.company.currency_id
        invoice.action_post()
        self.assertNotEqual(invoice.fyscalys_state, "done")

        avoir = self._comercom_return_invoice(sale, qty=2, price=1000.0)
        avoir.action_post()
        self.assertFalse(avoir.reversed_entry_id)
        self.assertFalse(avoir.fyscalys_reference_type)

    def test_already_set_reference_not_overridden(self):
        """Un avoir où le type/l'origine ont déjà été renseignés (à la main, ou par un autre mécanisme)
        n'est jamais réécrit par le module de liaison."""
        sale, invoice = self._confirmed_sale_with_normalized_invoice(qty=10, price=1000.0)
        other_sale, other_invoice = self._confirmed_sale_with_normalized_invoice(qty=5, price=1000.0)
        avoir = self._comercom_return_invoice(sale, qty=2, price=1000.0)
        avoir.fyscalys_reference_type = "COR"
        avoir.reversed_entry_id = other_invoice
        with patch.object(fc, "normalize", fake_normalize()):
            avoir.action_post()
        self.assertEqual(avoir.reversed_entry_id, other_invoice)
        self.assertEqual(avoir.fyscalys_reference_type, "COR")

# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class ProductTemplateMergeWizard(models.TransientModel):
    _name = "product.template.merge.wizard"
    _description = "Fusion des produits"

    source_template_ids = fields.Many2many(
        "product.template",
        string="Produits a fusionner",
        required=True,
        default=lambda self: self._default_source_template_ids(),
    )
    destination_template_id = fields.Many2one(
        "product.template",
        string="Produit de destination",
        required=True,
    )

    @api.model
    def _default_source_template_ids(self):
        active_ids = self.env.context.get("active_ids", [])
        return [(6, 0, active_ids)]

    @api.constrains("source_template_ids", "destination_template_id")
    def _check_destination_in_sources(self):
        for wizard in self:
            if wizard.destination_template_id and wizard.destination_template_id not in wizard.source_template_ids:
                raise UserError(_("Le produit de destination doit faire partie des produits selectionnes."))

    def action_merge(self):
        self.ensure_one()
        if len(self.source_template_ids) < 2:
            raise UserError(_("Veuillez selectionner au moins deux produits a fusionner."))

        destination = self.destination_template_id
        sources = self.source_template_ids - destination

        if not sources:
            raise UserError(_("Veuillez choisir au moins un produit source different du produit de destination."))

        source_variants = sources.mapped("product_variant_ids")
        boms = self.env["mrp.bom"].search([
            "|",
            ("product_tmpl_id", "in", sources.ids),
            ("product_id", "in", source_variants.ids),
        ])

        for bom in boms:
            vals = {"product_tmpl_id": destination.id}
            if bom.product_id and bom.product_id.product_tmpl_id != destination:
                vals["product_id"] = False
            bom.write(vals)

        sources.write({
            "active": False,
            "merged_into_id": destination.id,
        })

        return {"type": "ir.actions.act_window_close"}

# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    merged_into_id = fields.Many2one(
        "product.template",
        string="Merged Into",
        readonly=True,
        copy=False,
        help="Destination product used when this product was merged.",
    )

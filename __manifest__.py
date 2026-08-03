# -*- coding: utf-8 -*-
{
    "name": "Octavize - Product Template Merge",
    "version": "19.0.1.0.0",
    "category": "Inventory/Inventory",
    "summary": "Merge selected product templates into one destination product.",
    "author": "Octavize",
    "license": "LGPL-3",
    "depends": ["product", "mrp"],
    "data": [
        "security/ir.model.access.csv",
        "views/product_template_views.xml",
        "wizard/product_template_merge_wizard_views.xml"
    ],
    "installable": True,
    "application": False
}

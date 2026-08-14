from odoo import api, fields, models


class BaseDocumentLayout(models.TransientModel):
    _inherit = "base.document.layout"

    # Mismos nombres que en res.company: el template
    # web.styles_company_report se renderiza con el wizard como "company"
    # para el preview, así que un solo template sirve para ambos casos.
    arx_font_size = fields.Integer(
        related="company_id.arx_font_size", readonly=False
    )
    arx_lines_font_size = fields.Integer(
        related="company_id.arx_lines_font_size", readonly=False
    )
    arx_hide_taxes = fields.Boolean(
        related="company_id.arx_hide_taxes", readonly=False
    )
    arx_net_price_unit = fields.Boolean(
        related="company_id.arx_net_price_unit", readonly=False
    )
    arx_uom_inline = fields.Boolean(
        related="company_id.arx_uom_inline", readonly=False
    )
    arx_logo_height = fields.Integer(
        related="company_id.arx_logo_height", readonly=False
    )

    @api.depends("arx_font_size", "arx_lines_font_size", "arx_logo_height")
    def _compute_preview(self):
        # Solo extiende los triggers: el preview usa los tamaños vía
        # web.styles_company_report.
        return super()._compute_preview()

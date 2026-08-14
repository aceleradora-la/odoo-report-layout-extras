from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

# Campos propios que afectan el CSS de los reportes. web/models/models.py
# hardcodea su propio set (external_report_layout_id, font, primary_color,
# secondary_color) para regenerar el attachment de estilos, así que ante
# cambios en estos campos tenemos que disparar _update_asset_style() a mano.
ARX_STYLE_FIELDS = {
    "arx_font_size",
    "arx_lines_font_size",
    "arx_uom_inline",
    "arx_logo_height",
}


class ResCompany(models.Model):
    _inherit = "res.company"

    arx_font_size = fields.Integer(
        string="Tamaño de letra del documento (pt)",
        default=0,
        help="Tamaño de letra general de los documentos PDF, en puntos. "
        "0 = tamaño estándar de Odoo.",
    )
    arx_lines_font_size = fields.Integer(
        string="Tamaño de letra de las líneas (pt)",
        default=0,
        help="Tamaño de letra de la tabla de líneas (facturas, etc.), en "
        "puntos. 0 = tamaño estándar de Odoo.",
    )
    arx_hide_taxes = fields.Boolean(
        string="Ocultar impuestos en las líneas",
        help="Oculta la columna de impuestos/IVA de la tabla de líneas. Los "
        "totales siguen discriminando los impuestos según la letra del "
        "comprobante.",
    )
    arx_net_price_unit = fields.Boolean(
        string="Precio unitario neto",
        help="Muestra el precio unitario con todos los descuentos de la línea "
        "ya aplicados y oculta la columna de descuento.",
    )
    arx_logo_height = fields.Integer(
        string="Alto del logo (px)",
        default=0,
        help="Alto máximo del logo en los documentos PDF, en píxeles "
        "(el estándar de Odoo es 96 px). 0 = tamaño estándar. El ancho se "
        "ajusta solo manteniendo la proporción.",
    )
    arx_uom_inline = fields.Boolean(
        string="Unidades en la misma línea",
        help="En las líneas facturadas con un embalaje o unidad de medida "
        "distinta a la del producto, muestra la cantidad equivalente entre "
        "paréntesis en la misma línea (ej: 7,00 Caja x18 (126,00 Unidades)) "
        "en lugar de un segundo renglón.",
    )

    @api.constrains("arx_font_size", "arx_lines_font_size")
    def _check_arx_font_sizes(self):
        for company in self:
            for size in (company.arx_font_size, company.arx_lines_font_size):
                if size and not 5 <= size <= 16:
                    raise ValidationError(
                        _(
                            "El tamaño de letra debe ser 0 (estándar) o estar "
                            "entre 5 y 16 pt."
                        )
                    )

    @api.constrains("arx_logo_height")
    def _check_arx_logo_height(self):
        for company in self:
            if company.arx_logo_height and not 10 <= company.arx_logo_height <= 300:
                raise ValidationError(
                    _(
                        "El alto del logo debe ser 0 (estándar) o estar "
                        "entre 10 y 300 px."
                    )
                )

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        if any(not ARX_STYLE_FIELDS.isdisjoint(vals) for vals in vals_list):
            companies._update_asset_style()
        return companies

    def write(self, vals):
        res = super().write(vals)
        if not ARX_STYLE_FIELDS.isdisjoint(vals):
            self._update_asset_style()
        return res

{
    "name": "Diseño de documentos extra",
    "version": "19.0.1.2.1",
    "category": "Localization/Argentina",
    "author": "Aceleradora LA",
    "website": "https://github.com/aceleradora-la/odoo-report-layout-extras",
    "license": "AGPL-3",
    "summary": "Tamaño de letra configurable por empresa en los documentos PDF "
    "(general y de las líneas), opción de ocultar la columna de impuestos y de "
    "mostrar el precio unitario neto (con descuentos aplicados, sin columna de "
    "descuento). Integrado al asistente estándar de Diseño del documento y "
    "compatible con la localización argentina (l10n_ar / ingadhoc).",
    "description": """
Diseño de documentos extra
==========================

Opciones por empresa, integradas al asistente estándar de
**Ajustes → Diseño del documento**:

* Tamaño de letra general del documento (pt), con preview en vivo.
* Tamaño de letra de la tabla de líneas (pt), independiente del general.
* Ocultar la columna de impuestos/IVA de las líneas (los totales siguen
  discriminando IVA según la letra del comprobante).
* Precio unitario neto: muestra el unitario con todos los descuentos
  aplicados y elimina la columna de descuento. En comprobantes B a
  consumidor final el neto incluye IVA (usa ``_l10n_ar_prices_and_taxes``
  de ``l10n_ar``).

Extiende ``l10n_ar.report_invoice_document`` sin reemplazarlo y convive con
``l10n_ar_ux`` / ``l10n_ar_edi`` (CAE, QR de ARCA, letras A/B/C).
Configuración independiente por empresa (multi-company safe).
""",
    "depends": [
        "account",
        # Los xpaths de la tabla de líneas se aplican sobre la vista primary
        # l10n_ar.report_invoice_document (la que usan los comprobantes con
        # documento fiscal), después del diff de la localización.
        "l10n_ar",
    ],
    "data": [
        "views/base_document_layout_views.xml",
        "views/report_templates.xml",
        "views/report_invoice.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
}

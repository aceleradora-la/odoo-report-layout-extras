{
    "name": "Diseño de documentos extra",
    "version": "19.0.1.0.0",
    "category": "Localization/Argentina",
    "author": "Aceleradora LA",
    "website": "https://github.com/aceleradora-la/odoo-report-layout-extras",
    "license": "AGPL-3",
    "summary": "Tamaño de letra configurable por empresa en los documentos PDF "
    "(general y de las líneas), opción de ocultar la columna de impuestos y de "
    "mostrar el precio unitario neto (con descuentos aplicados, sin columna de "
    "descuento). Integrado al asistente estándar de Diseño del documento y "
    "compatible con la localización argentina (l10n_ar / ingadhoc).",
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

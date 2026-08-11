{
    "name": "Diseño de documentos extra - Inventario",
    "version": "19.0.1.0.0",
    "category": "Localization/Argentina",
    "author": "Aceleradora LA",
    "website": "https://github.com/aceleradora-la/odoo-report-layout-extras",
    "license": "AGPL-3",
    "summary": "Aplica el tamaño de letra configurado en Diseño del documento "
    "a los reportes de Inventario: Operaciones de recolección (picking) y "
    "Remito (delivery slip).",
    "description": """
Diseño de documentos extra - Inventario
=======================================

Extiende ``report_layout_extras`` a los reportes PDF de Inventario:

* **Operaciones de recolección** (``stock.report_picking``): toma el tamaño
  de letra general y el de líneas configurados por empresa (este reporte no
  usa el layout externo, por lo que se le inyecta el scope de empresa).
* **Remito** (``stock.report_delivery_document``): sus tablas de movimientos
  toman el tamaño de letra de líneas.

Se instala automáticamente cuando ``report_layout_extras`` y ``stock`` están
instalados.
""",
    "depends": [
        "report_layout_extras",
        "stock",
    ],
    "data": [
        "views/report_stock_templates.xml",
    ],
    "installable": True,
    "auto_install": True,
    "application": False,
}

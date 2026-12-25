{
    "name": "Cronograma imprimible del proyecto",
    "version": "19.0.1.0.0",
    "category": "Project",
    "author": "Aceleradora LA",
    "website": "https://github.com/aceleradora-la/odoo-report-layout-extras",
    "license": "AGPL-3",
    "summary": "Diagrama de Gantt del proyecto en PDF, agrupado por hitos, "
    "con la identidad Punto de aceleradora.",
    # project_timeline (OCA) aporta planned_date_start / planned_date_end.
    # Sin código Python: también se puede instalar con Importar módulo.
    "depends": ["project_timeline"],
    "data": [
        "report/project_gantt_templates.xml",
        "report/project_gantt_report.xml",
    ],
    "installable": True,
    "auto_install": False,
    "application": False,
}

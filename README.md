# odoo-report-layout-extras

Módulos de Odoo para personalizar el diseño de los documentos PDF (facturas,
notas de crédito, etc.), pensados para convivir con la localización argentina
(`l10n_ar` core + módulos de ingadhoc).

Una branch por versión de Odoo: `17.0`, `18.0`, `19.0`.

## Módulos

### `report_layout_extras`

Agrega opciones por empresa al asistente estándar **Ajustes → Diseño del
documento**:

| Opción | Descripción |
|---|---|
| Tamaño de letra (pt) | Tamaño general del documento. 0 = estándar de Odoo. |
| Tamaño líneas (pt) | Tamaño de la tabla de líneas (donde la letra suele salir muy grande). 0 = estándar. |
| Alto del logo (px) | Alto máximo del logo en los documentos (estándar de Odoo: 96 px). El ancho mantiene la proporción. 0 = estándar. |
| Ocultar impuestos | Oculta la columna de impuestos/IVA de las líneas. Los totales siguen discriminando IVA según la letra del comprobante. |
| Precio unitario neto | Muestra el unitario con todos los descuentos ya aplicados y elimina la columna de descuento. En comprobantes B a consumidor final el neto incluye IVA (usa `_l10n_ar_prices_and_taxes` de `l10n_ar`). |
| Unidades en la misma línea | En líneas facturadas con embalaje (ej. "Caja x18"), muestra la cantidad equivalente entre paréntesis en la misma línea — `7,00 Caja x18 (126,00 Unidades)` — en lugar de un segundo renglón. |

Notas:

- Los tamaños de letra se ven en vivo en el preview del asistente. Las
  opciones de impuestos/precio neto **no** se reflejan en el preview (es una
  factura de muestra estática): verificarlas imprimiendo un PDF real.
- Multi-company: cada empresa tiene su propia configuración.
- Los cambios en la tabla de líneas se aplican sobre
  `l10n_ar.report_invoice_document`, después de `l10n_ar_ux` / `l10n_ar_edi`
  si están instalados. Los reportes sin documento fiscal no se modifican.
- El valor del precio neto es solo visual (los totales no cambian); con
  descuentos de muchos decimales puede diferir ±0,01 del subtotal ÷ cantidad
  por redondeo.

### `report_layout_extras_stock`

Extiende los tamaños de letra a los reportes de Inventario (se instala solo
cuando `report_layout_extras` y `stock` están presentes):

- **Operaciones de recolección** (`stock.report_picking`): tamaño general y
  de líneas. Este reporte no usa el layout externo, así que el módulo le
  inyecta el scope de empresa (`o_company_X_layout`) al `div.page` — en
  impresión batch cada picking respeta la configuración de su empresa.
- **Remito** (`stock.report_delivery_document`): sus tablas de movimientos
  toman el tamaño de líneas vía la clase opt-in `arx_lines_table`.

Para sumar cualquier otro reporte interno: si no usa `web.external_layout`,
agregarle la clase `o_company_#{o.company_id.id}_layout` a su contenedor;
para que una tabla tome el tamaño de líneas, agregarle la clase
`arx_lines_table`.

### `project_gantt_report`

Diagrama de Gantt del proyecto en PDF A4 apaisado, con la identidad Punto. Se
imprime desde el proyecto: **engranaje → Imprimir → Cronograma (Gantt)**.

- Muestra las tareas principales agrupadas por hito (las subtareas y las
  canceladas no salen). Usa las fechas planificadas de `project_timeline`
  (OCA) y, si falta el fin, la fecha límite.
- El color sale de las fechas y del estado: terminada (tarea hecha o hito
  alcanzado), atrasada, en curso o próxima.
- El logo es el de la empresa del proyecto.
- No tiene código Python: se instala desde el addons path o subiendo el zip
  en **Aplicaciones → Importar módulo**. Requiere `project_timeline`.

#### Portar a otra versión de Odoo

`views/report_invoice.xml` es el único archivo dependiente de la versión: los
anchors (names de th/td, `display_discount`, condiciones de l10n_ar) deben
re-verificarse contra la **vista combinada** de `l10n_ar.report_invoice_document`
de esa versión (modo desarrollador → Ajustes Técnicos → Vistas).

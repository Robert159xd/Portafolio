# Dashboard de ventas en Excel

Dashboard con indicadores y 4 gráficos, construido con **fórmulas** (no valores fijos): si cambias los datos, todo se actualiza.

## Hojas
- **Dashboard**: 4 indicadores (ventas totales, unidades, registros, venta promedio) y gráficos por mes, producto, ciudad y categoría.
- **Calculos**: tablas resumen con `SUMIFS` que alimentan los gráficos.
- **Datos**: 48 registros ficticios de ventas, con filtros y fila fija.

## Conceptos que practiqué
`SUMIFS`, `SUMA`, `CONTAR`, `SI.ERROR`, gráficos de columnas, barras y circular, formato profesional, separación entre datos, cálculos y presentación.

## Cómo usarlo con tus datos
Reemplaza las columnas A, C, D, E, F y G de la hoja *Datos*. Las columnas B (Mes) y H (Total) son fórmulas.

## Nota
`generar_dashboard.py` es el script (Python + openpyxl) con el que se generó el archivo.

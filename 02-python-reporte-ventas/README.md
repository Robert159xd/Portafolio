# Reporte automático de ventas (Python + pandas)

Script que toma un CSV de ventas **con datos sucios**, lo limpia y genera un reporte en Excel con 4 hojas: datos limpios, ventas por mes, por producto y por ciudad.

## Qué limpia
- Filas duplicadas
- Espacios y mayúsculas/minúsculas inconsistentes
- Fechas, cantidades y precios inválidos
- Cantidades o precios negativos

## Cómo usarlo
```bash
pip install -r requirements.txt
python reporte_ventas.py                 # usa ventas_ejemplo.csv
python reporte_ventas.py mis_datos.csv   # usa tu propio archivo
```
El CSV debe tener las columnas: `fecha, producto, cantidad, precio, ciudad`.

## Ideas para mejorarlo
- Agregar gráficos con matplotlib
- Enviar el reporte por correo automáticamente
- Leer los datos directo desde SQL Server con `pyodbc`

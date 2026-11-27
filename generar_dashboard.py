import random
from datetime import date, timedelta
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.worksheet.properties import PageSetupProperties

random.seed(7)
F = "Arial"
AZUL = "1F4E78"
CLARO = "DDEBF7"

productos = [
    ("Laptop 14\"", "Cómputo", 2100.00),
    ("Monitor 24\"", "Cómputo", 650.00),
    ("Teclado mecánico", "Accesorios", 180.00),
    ("Mouse inalámbrico", "Accesorios", 45.00),
    ("Router WiFi 6", "Redes", 320.00),
    ("Cable UTP Cat6 (m)", "Redes", 2.50),
]
ciudades = ["Chachapoyas", "Bagua", "Lima", "Chiclayo"]
pesos_c = [4, 2, 2, 1]

wb = Workbook()
dash = wb.active
dash.title = "Dashboard"
calc = wb.create_sheet("Calculos")
datos = wb.create_sheet("Datos")

# ---------- DATOS ----------
heads = ["Fecha", "Mes", "Producto", "Categoría", "Ciudad", "Cantidad", "Precio (S/)", "Total (S/)"]
for i, h in enumerate(heads, 1):
    c = datos.cell(row=1, column=i, value=h)
    c.font = Font(name=F, bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=AZUL)
    c.alignment = Alignment(horizontal="center")

fila = 2
d0 = date(2025, 6, 1)
for _ in range(48):
    f = d0 + timedelta(days=random.randint(0, 182))
    nombre, cat, precio = random.choice(productos)
    ciudad = random.choices(ciudades, pesos_c)[0]
    if nombre.startswith("Cable"):
        cant = random.choice([20, 50, 100, 150])
    elif nombre.startswith("Mouse"):
        cant = random.randint(1, 5)
    else:
        cant = random.randint(1, 3)
    datos.cell(row=fila, column=1, value=f).number_format = "dd/mm/yyyy"
    datos.cell(row=fila, column=2, value=f"=MONTH(A{fila})")
    datos.cell(row=fila, column=3, value=nombre)
    datos.cell(row=fila, column=4, value=cat)
    datos.cell(row=fila, column=5, value=ciudad)
    datos.cell(row=fila, column=6, value=cant)
    datos.cell(row=fila, column=7, value=precio).number_format = '#,##0.00'
    datos.cell(row=fila, column=8, value=f"=F{fila}*G{fila}").number_format = '#,##0.00'
    fila += 1
ultima = fila - 1
# ordenar visualmente por fecha: reescribir filas ordenadas
filas = []
for r in range(2, ultima + 1):
    filas.append([datos.cell(row=r, column=c).value for c in (1, 3, 4, 5, 6, 7)])
filas.sort(key=lambda x: x[0])
for i, (f, n, cat, ci, cant, pr) in enumerate(filas, 2):
    datos.cell(row=i, column=1, value=f)
    datos.cell(row=i, column=3, value=n)
    datos.cell(row=i, column=4, value=cat)
    datos.cell(row=i, column=5, value=ci)
    datos.cell(row=i, column=6, value=cant)
    datos.cell(row=i, column=7, value=pr)

for row in datos.iter_rows(min_row=2, max_row=ultima):
    for c in row:
        c.font = Font(name=F)
for col, w in zip("ABCDEFGH", [12, 7, 22, 14, 14, 10, 12, 14]):
    datos.column_dimensions[col].width = w
datos.freeze_panes = "A2"
datos.auto_filter.ref = f"A1:H{ultima}"
datos["J1"] = "Nota"
datos["J1"].font = Font(name=F, bold=True)
datos["J2"] = "Datos ficticios de ejemplo. Para usar los tuyos: reemplaza las columnas A, C, D, E, F y G."
datos["J3"] = "Las columnas B (Mes) y H (Total) son fórmulas; cópialas hacia abajo si agregas filas."
datos["J4"] = "Las tablas del dashboard leen hasta la fila 500."
for r in (2, 3, 4):
    datos[f"J{r}"].font = Font(name=F, italic=True, color="595959")

R = 500  # rango de lectura
rng = lambda col: f"Datos!${col}$2:${col}${R}"

# ---------- CALCULOS ----------
def titulo(ws, celda, texto):
    ws[celda] = texto
    ws[celda].font = Font(name=F, bold=True, size=12, color=AZUL)

def cabecera(ws, fila, col, textos):
    for i, t in enumerate(textos):
        c = ws.cell(row=fila, column=col + i, value=t)
        c.font = Font(name=F, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=AZUL)
        c.alignment = Alignment(horizontal="center")

# Por mes
titulo(calc, "A1", "Ventas por mes")
cabecera(calc, 2, 1, ["N° mes", "Mes", "Ventas (S/)"])
meses = [(6, "Jun"), (7, "Jul"), (8, "Ago"), (9, "Sep"), (10, "Oct"), (11, "Nov")]
for i, (n, nom) in enumerate(meses, 3):
    calc.cell(row=i, column=1, value=n)
    calc.cell(row=i, column=2, value=nom)
    calc.cell(row=i, column=3, value=f"=SUMIFS({rng('H')},{rng('B')},A{i})").number_format = '#,##0'
mes_fin = 2 + len(meses)

# Por producto
titulo(calc, "E1", "Ventas por producto")
cabecera(calc, 2, 5, ["Producto", "Unidades", "Ventas (S/)"])
for i, (nom, _, _) in enumerate(productos, 3):
    calc.cell(row=i, column=5, value=nom)
    calc.cell(row=i, column=6, value=f"=SUMIFS({rng('F')},{rng('C')},E{i})").number_format = '#,##0'
    calc.cell(row=i, column=7, value=f"=SUMIFS({rng('H')},{rng('C')},E{i})").number_format = '#,##0'
prod_fin = 2 + len(productos)

# Por ciudad
titulo(calc, "I1", "Ventas por ciudad")
cabecera(calc, 2, 9, ["Ciudad", "Ventas (S/)"])
for i, ci in enumerate(ciudades, 3):
    calc.cell(row=i, column=9, value=ci)
    calc.cell(row=i, column=10, value=f"=SUMIFS({rng('H')},{rng('E')},I{i})").number_format = '#,##0'
ciu_fin = 2 + len(ciudades)

# Por categoría
titulo(calc, "L1", "Ventas por categoría")
cabecera(calc, 2, 12, ["Categoría", "Ventas (S/)", "% del total"])
cats = ["Cómputo", "Accesorios", "Redes"]
for i, ct in enumerate(cats, 3):
    calc.cell(row=i, column=12, value=ct)
    calc.cell(row=i, column=13, value=f"=SUMIFS({rng('H')},{rng('D')},L{i})").number_format = '#,##0'
    calc.cell(row=i, column=14, value=f"=IFERROR(M{i}/SUM($M$3:$M${2+len(cats)}),0)").number_format = '0.0%'

for row in calc.iter_rows(min_row=3, max_row=12):
    for c in row:
        if c.font.name != F or not c.font.bold:
            c.font = Font(name=F)
for col, w in zip("ABCDEFGHIJKLMN", [8, 8, 13, 3, 22, 10, 13, 3, 14, 13, 3, 13, 13, 12]):
    calc.column_dimensions[col].width = w

# ---------- DASHBOARD ----------
dash.sheet_view.showGridLines = False
dash.merge_cells("A1:L1")
dash["A1"] = "Dashboard de ventas"
dash["A1"].font = Font(name=F, bold=True, size=20, color="FFFFFF")
dash["A1"].fill = PatternFill("solid", fgColor=AZUL)
dash["A1"].alignment = Alignment(vertical="center", indent=1)
dash.row_dimensions[1].height = 38
dash.merge_cells("A2:L2")
dash["A2"] = "Tienda de tecnología · junio–noviembre 2025 · datos ficticios de ejemplo"
dash["A2"].font = Font(name=F, italic=True, color="595959")

kpis = [
    ("Ventas totales (S/)", f"=SUM({rng('H')})", '#,##0'),
    ("Unidades vendidas", f"=SUM({rng('F')})", '#,##0'),
    ("N° de registros", f"=COUNT({rng('H')})", '#,##0'),
    ("Venta promedio (S/)", f"=IFERROR(A5/E5,0)", '#,##0.00'),
]
cols = ["A", "C", "E", "I"]
# cada KPI ocupa 2 columnas combinadas; ubicamos en A-B, C-D, E-F, G-H
pos = [("A", "B"), ("C", "D"), ("E", "F"), ("G", "H")]
kpis[3] = ("Venta promedio (S/)", "=IFERROR(A5/E5,0)", '#,##0.00')
for (c1, c2), (lab, fm, nf) in zip(pos, kpis):
    dash.merge_cells(f"{c1}4:{c2}4")
    dash.merge_cells(f"{c1}5:{c2}5")
    dash[f"{c1}4"] = lab
    dash[f"{c1}4"].font = Font(name=F, size=9, color="595959", bold=True)
    dash[f"{c1}4"].alignment = Alignment(horizontal="center")
    dash[f"{c1}5"] = fm
    dash[f"{c1}5"].number_format = nf
    dash[f"{c1}5"].font = Font(name=F, size=18, bold=True, color=AZUL)
    dash[f"{c1}5"].alignment = Alignment(horizontal="center")
    for cc in (c1, c2):
        for r in (4, 5):
            dash[f"{cc}{r}"].fill = PatternFill("solid", fgColor=CLARO)
dash.row_dimensions[5].height = 30
for col in "ABCDEFGHIJKL":
    dash.column_dimensions[col].width = 11

def estilo_grafico(ch, titulo_txt):
    ch.title = titulo_txt
    ch.roundedCorners = False
    ch.title.overlay = False

# Ventas por mes (columnas)
c1 = BarChart(); c1.type = "col"
estilo_grafico(c1, "Ventas por mes (S/)")
c1.add_data(Reference(calc, min_col=3, min_row=2, max_row=mes_fin), titles_from_data=True)
c1.set_categories(Reference(calc, min_col=2, min_row=3, max_row=mes_fin))
c1.legend = None
c1.x_axis.delete = False; c1.y_axis.delete = False
c1.y_axis.numFmt = '#,##0'
c1.height, c1.width = 7.5, 13.5
dash.add_chart(c1, "A7")

# Ventas por producto (barras horizontales)
c2 = BarChart(); c2.type = "bar"
estilo_grafico(c2, "Ventas por producto (S/)")
c2.add_data(Reference(calc, min_col=7, min_row=2, max_row=prod_fin), titles_from_data=True)
c2.set_categories(Reference(calc, min_col=5, min_row=3, max_row=prod_fin))
c2.legend = None
c2.x_axis.delete = False; c2.y_axis.delete = False
c2.y_axis.numFmt = '#,##0'
c2.height, c2.width = 7.5, 13.5
dash.add_chart(c2, "G7")

# Por ciudad (torta)
c3 = PieChart()
estilo_grafico(c3, "Ventas por ciudad")
c3.add_data(Reference(calc, min_col=10, min_row=2, max_row=ciu_fin), titles_from_data=True)
c3.set_categories(Reference(calc, min_col=9, min_row=3, max_row=ciu_fin))
c3.dataLabels = DataLabelList(); c3.dataLabels.showPercent = True
c3.dataLabels.showVal = False; c3.dataLabels.showCatName = False; c3.dataLabels.showSerName = False
c3.legend.position = "r"; c3.legend.overlay = False
c3.height, c3.width = 7.5, 13.5
dash.add_chart(c3, "A23")

# Por categoría (columnas)
c4 = BarChart(); c4.type = "col"
estilo_grafico(c4, "Ventas por categoría (S/)")
c4.add_data(Reference(calc, min_col=13, min_row=2, max_row=2 + len(cats)), titles_from_data=True)
c4.set_categories(Reference(calc, min_col=12, min_row=3, max_row=2 + len(cats)))
c4.legend = None
c4.x_axis.delete = False; c4.y_axis.delete = False
c4.y_axis.numFmt = '#,##0'
c4.height, c4.width = 7.5, 13.5
dash.add_chart(c4, "G23")

dash.page_setup.orientation = "landscape"
dash.page_setup.fitToWidth = 1
dash.page_setup.fitToHeight = 1
dash.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
wb.save("dashboard_ventas.xlsx")
print("ok", ultima)

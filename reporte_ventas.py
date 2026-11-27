"""
Reporte automático de ventas.

Lee un CSV de ventas (con datos sucios), lo limpia con pandas,
calcula indicadores y exporta un reporte en Excel.

Uso:
    python reporte_ventas.py              # usa ventas_ejemplo.csv
    python reporte_ventas.py mis_datos.csv
"""
import sys
from pathlib import Path

import pandas as pd

ENTRADA_POR_DEFECTO = "ventas_ejemplo.csv"
SALIDA = "reporte_ventas.xlsx"


def cargar_y_limpiar(ruta: str) -> pd.DataFrame:
    df = pd.read_csv(ruta)

    # Nombres de columnas uniformes
    df.columns = df.columns.str.strip().str.lower()

    # Quitar duplicados exactos
    df = df.drop_duplicates()

    # Texto: quitar espacios y unificar mayúsculas
    for col in ("producto", "ciudad"):
        df[col] = df[col].astype(str).str.strip().str.title()

    # Tipos de datos: valores inválidos pasan a NaN
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")
    df["precio"] = pd.to_numeric(df["precio"], errors="coerce")

    # Eliminar filas inservibles
    df = df.dropna(subset=["fecha", "cantidad", "precio"])
    df = df[(df["cantidad"] > 0) & (df["precio"] > 0)]

    df["total"] = df["cantidad"] * df["precio"]
    df["mes"] = df["fecha"].dt.to_period("M").astype(str)
    return df


def generar_reporte(df: pd.DataFrame, salida: str) -> None:
    por_mes = df.groupby("mes", as_index=False)["total"].sum()
    por_producto = (
        df.groupby("producto", as_index=False)
        .agg(unidades=("cantidad", "sum"), ingresos=("total", "sum"))
        .sort_values("ingresos", ascending=False)
    )
    por_ciudad = (
        df.groupby("ciudad", as_index=False)["total"].sum()
        .sort_values("total", ascending=False)
    )

    with pd.ExcelWriter(salida) as writer:
        df.to_excel(writer, sheet_name="Datos limpios", index=False)
        por_mes.to_excel(writer, sheet_name="Por mes", index=False)
        por_producto.to_excel(writer, sheet_name="Por producto", index=False)
        por_ciudad.to_excel(writer, sheet_name="Por ciudad", index=False)

    print(f"Filas limpias: {len(df)}")
    print(f"Ventas totales: S/ {df['total'].sum():,.2f}")
    print(f"Producto estrella: {por_producto.iloc[0]['producto']}")
    print(f"Reporte guardado en: {salida}")


if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else ENTRADA_POR_DEFECTO
    if not Path(ruta).exists():
        sys.exit(f"No se encontró el archivo: {ruta}")
    generar_reporte(cargar_y_limpiar(ruta), SALIDA)

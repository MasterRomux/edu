import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# CONFIGURACIÓN DE LA PÁGINA
# =====================================

st.set_page_config(
    page_title="PharmaProfit Optimizer",
    layout="centered"
)

st.title("PharmaProfit Optimizer")
st.write(
    "Optimización de ganancias mediante cálculo diferencial."
)

# =====================================
# ENTRADA DE DATOS
# =====================================

st.header("Datos del negocio")

precio = st.number_input(
    "Precio de venta por caja ($)",
    min_value=0.0,
    value=50.0
)

costo = st.number_input(
    "Costo de producción por caja ($)",
    min_value=0.0,
    value=20.0
)

costos_fijos = st.number_input(
    "Costos fijos ($)",
    min_value=0.0,
    value=1000.0
)

cantidad_maxima = st.number_input(
    "Cantidad máxima estimada de cajas que puede vender el mercado",
    min_value=1,
    value=1500
)

# =====================================
# VALIDACIÓN
# =====================================

if precio <= costo:
    st.error(
        "El precio de venta debe ser mayor que el costo de producción."
    )
    st.stop()

# =====================================
# COEFICIENTE DE DEMANDA AUTOMÁTICO
# =====================================

coeficiente = (precio - costo) / cantidad_maxima

st.info(
    f"Coeficiente de demanda calculado automáticamente: {coeficiente:.4f}"
)

# =====================================
# FUNCIÓN DE GANANCIA
# =====================================

x = sp.Symbol("x")

ganancia = (
    -coeficiente * x**2
    + (precio - costo) * x
    - costos_fijos
)

st.header("Función de ganancia")

st.write(
    "La función utilizada es:"
)

st.latex(
    "G(x)=" + sp.latex(sp.expand(ganancia))
)

# =====================================
# CÁLCULO DIFERENCIAL
# =====================================

st.header("Cálculos")

# Primera derivada
derivada = sp.diff(ganancia, x)

st.subheader("Primera derivada")

st.latex(
    "G'(x)=" + sp.latex(derivada)
)

# Punto crítico
punto_critico = sp.solve(derivada, x)[0]

st.subheader("Punto crítico")

st.latex(
    f"x = {float(punto_critico):.2f}"
)

# Segunda derivada
segunda_derivada = sp.diff(derivada, x)

st.subheader("Segunda derivada")

st.latex(
    "G''(x)=" + sp.latex(segunda_derivada)
)

# Clasificación
if float(segunda_derivada) < 0:
    tipo = "Máximo"
elif float(segunda_derivada) > 0:
    tipo = "Mínimo"
else:
    tipo = "Punto de inflexión"

st.success(
    f"El punto crítico corresponde a un {tipo}"
)

# =====================================
# RESULTADOS
# =====================================

ganancia_optima = ganancia.subs(
    x,
    punto_critico
)

ganancia_optima = float(ganancia_optima)

st.header("Resultado")

st.write(
    f"📦 Cantidad óptima de cajas: {float(punto_critico):.2f}"
)

st.write(
    f"💰 Ganancia máxima: ${ganancia_optima:,.2f}"
)

if ganancia_optima < 0:
    st.warning(
        "Incluso en el punto óptimo la ganancia es negativa."
    )

# =====================================
# INTERPRETACIÓN
# =====================================

st.subheader("Interpretación")

st.write(
    f"""
Para maximizar la ganancia, la empresa debería producir y vender
aproximadamente **{float(punto_critico):.0f} cajas**.

Con esa producción se obtendría una ganancia aproximada de
**${ganancia_optima:,.2f}**.
"""
)

# =====================================
# GRÁFICA
# =====================================

st.header("Gráfica de la función")

x_max = max(
    float(punto_critico) * 2,
    cantidad_maxima
)

x_vals = np.linspace(
    0,
    x_max,
    500
)

y_vals = (
    -coeficiente * x_vals**2
    + (precio - costo) * x_vals
    - costos_fijos
)

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(
    x_vals,
    y_vals,
    color="#9B59B6",
    linewidth=2,
    label="Ganancia G(x)"
)

ax.fill_between(
    x_vals,
    y_vals,
    0,
    where=(y_vals < 0),
    alpha=0.3,
    color="red",
    label="Pérdidas"
)

ax.scatter(
    float(punto_critico),
    ganancia_optima,
    color="#512E5F",
    s=150,
    label="Punto óptimo",
    zorder=5
)

ax.set_title("Función de Ganancia")
ax.set_xlabel("Cantidad de cajas")
ax.set_ylabel("Ganancia ($)")
ax.grid(True)
ax.legend()

st.pyplot(fig)

# =====================================
# TABLA RESUMEN
# =====================================

st.header("Resumen")

st.table(
    {
        "Concepto": [
            "Precio de venta",
            "Costo de producción",
            "Costos fijos",
            "Ventas máximas estimadas",
            "Coeficiente de demanda",
            "Cantidad óptima",
            "Ganancia máxima",
            "Clasificación"
        ],
        "Valor": [
            f"${precio:,.2f}",
            f"${costo:,.2f}",
            f"${costos_fijos:,.2f}",
            f"{cantidad_maxima:,.0f} cajas",
            f"{coeficiente:.4f}",
            f"{float(punto_critico):.2f}",
            f"${ganancia_optima:,.2f}",
            tipo
        ]
    }
)

# =====================================
# PIE DE PÁGINA
# =====================================

st.markdown("---")

st.caption(
    "Aplicación desarrollada para el análisis de máximos y mínimos mediante derivadas."
)
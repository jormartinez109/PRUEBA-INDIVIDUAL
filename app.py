# Panel de control · Electricidad en España
# Lee la base de datos que crea el cuaderno (datos/electricidad.db). No descarga ni entrena nada.
# Para abrirlo:  streamlit run app.py

import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

BD = Path(__file__).parent / "datos" / "electricidad.db"
AZUL, NARANJA, GRIS = "#2a78d6", "#eb6834", "#8a8983"
COLORES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

st.set_page_config(page_title="Electricidad en España", page_icon="⚡", layout="wide")


# ── 1 · Datos ─────────────────────────────────────────────────────────────────
@st.cache_data
def leer(consulta):
    # Lanza una consulta SQL a la base de datos y devuelve una tabla.
    with sqlite3.connect(BD) as conexion:
        tabla = pd.read_sql(consulta, conexion)
    if "fecha" in tabla:
        tabla["fecha"] = pd.to_datetime(tabla["fecha"])
    return tabla


if not BD.exists():
    st.error("No encuentro datos/electricidad.db. Ejecuta antes el cuaderno entero: es el que crea la base de datos.")
    st.stop()

with sqlite3.connect(BD) as conexion:
    tablas = {fila[0] for fila in conexion.execute("SELECT name FROM sqlite_master")}
faltan = {"tabla_dias", "generacion", "predicciones"} - tablas
if faltan:
    st.error("A la base de datos le faltan tablas: " + ", ".join(sorted(faltan))
             + ". El cuaderno está a medias: ejecútalo entero (hasta el paso 6) y recarga esta página.")
    st.stop()

dias = leer("SELECT * FROM tabla_dias")
generacion = leer("SELECT * FROM generacion")
predicciones = leer("SELECT * FROM predicciones")

dias["dia_semana"] = dias["fecha"].dt.dayofweek.map(dict(enumerate(DIAS)))
dias["tipo_dia"] = "Laborable"
dias.loc[(dias["fecha"].dt.dayofweek >= 5) | (dias["festivo"] == 1), "tipo_dia"] = "Fin de semana o festivo"


# ── 2 · Filtro de fechas (barra lateral) ──────────────────────────────────────
primero, ultimo = dias["fecha"].min().date(), dias["fecha"].max().date()

st.sidebar.header("Periodo")
desde, hasta = st.sidebar.slider("Fechas que se muestran", min_value=primero, max_value=ultimo,
                                 value=(primero, ultimo), format="DD/MM/YYYY")
st.sidebar.caption("El filtro afecta a las pestañas de demanda, generación y temperatura. "
                   "Los indicadores y la predicción usan siempre los últimos datos.")
st.sidebar.divider()
st.sidebar.caption(f"Datos de Red Eléctrica y Open-Meteo, del {primero:%d/%m/%Y} al {ultimo:%d/%m/%Y}.")

en_periodo = dias[(dias["fecha"].dt.date >= desde) & (dias["fecha"].dt.date <= hasta)]
gen_periodo = generacion[(generacion["fecha"].dt.date >= desde) & (generacion["fecha"].dt.date <= hasta)]


# ── 3 · Cabecera e indicadores ────────────────────────────────────────────────
st.title("⚡ Electricidad en España")
st.caption("¿Cuánta electricidad gastará España mañana? Panel hecho con los datos del cuaderno.")

ultimo_dia = dias.iloc[-1]
gen_30 = generacion[generacion["fecha"] > generacion["fecha"].max() - pd.Timedelta(days=30)]
pct_renovable = 100 * gen_30.loc[gen_30["tipo"] == "Renovable", "gwh"].sum() / gen_30["gwh"].sum()
examen = predicciones.dropna(subset=["real_gwh"])
siguiente = predicciones[predicciones["real_gwh"].isna()].iloc[-1]
error_modelo = (examen["modelo_gwh"] - examen["real_gwh"]).abs().mean()
error_base = (examen["base_gwh"] - examen["real_gwh"]).abs().mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric(f"Demanda del {ultimo_dia['fecha']:%d/%m} ({ultimo_dia['dia_semana']})", f"{ultimo_dia['demanda_gwh']:.0f} GWh",
          delta=f"{ultimo_dia['demanda_gwh'] - ultimo_dia['demanda_hace_7']:+.0f} GWh frente a hace 7 días", delta_color="off")
c2.metric("Media de los últimos 30 días", f"{dias['demanda_gwh'].tail(30).mean():.0f} GWh")
c3.metric("Renovable, últimos 30 días", f"{pct_renovable:.0f} %")
c4.metric(f"Predicción para el {siguiente['fecha']:%d/%m} ({DIAS[siguiente['fecha'].dayofweek]})", f"{siguiente['modelo_gwh']:.0f} GWh",
          help=f"El modelo se equivoca de media en ± {error_modelo:.0f} GWh.")
c4.caption(f"± {error_modelo:.0f} GWh de error habitual")

pestaña_demanda, pestaña_generacion, pestaña_temperatura, pestaña_prediccion = st.tabs(
    ["Demanda", "Generación", "Temperatura", "Predicción"])


def retocar(figura, eje_y, alto=380):
    # Aspecto común de todos los gráficos.
    figura.update_layout(height=alto, margin=dict(l=10, r=10, t=30, b=10), yaxis_title=eje_y, xaxis_title=None,
                         legend=dict(orientation="h", y=1.08, x=0, title=None), hovermode="x unified")
    figura.update_xaxes(tickformat="%d/%m/%y", hoverformat="%d/%m/%Y")
    return figura


# ── 4 · Pestaña «Demanda» ─────────────────────────────────────────────────────
with pestaña_demanda:
    st.subheader("Demanda de cada día")
    suavizar = st.toggle("Añadir la media de 30 días", value=True)

    figura = go.Figure()
    figura.add_scatter(x=en_periodo["fecha"], y=en_periodo["demanda_gwh"], name="Cada día", mode="lines",
                       line=dict(color=AZUL, width=1), opacity=0.5 if suavizar else 1)
    if suavizar:
        figura.add_scatter(x=en_periodo["fecha"], y=en_periodo["demanda_gwh"].rolling(30, center=True).mean(),
                           name="Media de 30 días", mode="lines", line=dict(color=AZUL, width=2.5))
    figura.update_traces(hovertemplate="%{y:.0f} GWh")
    st.plotly_chart(retocar(figura, "GWh al día"), width="stretch")

    izquierda, derecha = st.columns(2)
    with izquierda:
        st.subheader("Según el día de la semana")
        por_dia = en_periodo.groupby("dia_semana")["demanda_gwh"].mean().reindex(DIAS).reset_index()
        figura = px.bar(por_dia, x="dia_semana", y="demanda_gwh", text_auto=".0f", color_discrete_sequence=[AZUL])
        figura.update_traces(hovertemplate="%{y:.0f} GWh<extra></extra>")
        st.plotly_chart(retocar(figura, "GWh al día (media)", alto=320), width="stretch")
    with derecha:
        st.subheader("Los cinco días de menos consumo")
        minimos = en_periodo.nsmallest(5, "demanda_gwh")[["fecha", "dia_semana", "demanda_gwh", "festivo"]]
        st.dataframe(minimos, hide_index=True, width="stretch", column_config={
            "fecha": st.column_config.DateColumn("Fecha", format="DD/MM/YYYY"),
            "dia_semana": "Día",
            "demanda_gwh": st.column_config.NumberColumn("Demanda (GWh)", format="%.0f"),
            "festivo": st.column_config.CheckboxColumn("Festivo nacional"),
        })
        st.caption("Si el periodo incluye el 28/04/2025, aparece el primero: es el día del apagón.")


# ── 5 · Pestaña «Generación» ──────────────────────────────────────────────────
with pestaña_generacion:
    st.subheader("Con qué se produce la electricidad")

    # Las seis tecnologías mayores de todo el histórico tienen siempre el mismo color; el resto va en «Otras».
    principales = generacion.groupby("tecnologia")["gwh"].sum().nlargest(6).index.tolist()
    gen = gen_periodo.assign(grupo=gen_periodo["tecnologia"].where(gen_periodo["tecnologia"].isin(principales), "Otras"),
                             mes=gen_periodo["fecha"].dt.to_period("M").dt.to_timestamp())
    # Media diaria de cada mes (y no el total), para que un mes a medias se pueda comparar con los demás.
    dias_del_mes = gen.groupby("mes")["fecha"].nunique().rename("dias")
    por_mes = gen.groupby(["mes", "grupo"])["gwh"].sum().reset_index().merge(dias_del_mes, on="mes")
    por_mes["gwh"] = por_mes["gwh"] / por_mes["dias"]

    figura = px.bar(por_mes, x="mes", y="gwh", color="grupo", category_orders={"grupo": principales + ["Otras"]},
                    color_discrete_sequence=COLORES)
    figura.update_traces(hovertemplate="%{y:.0f} GWh", marker_line_width=0)
    figura.update_layout(bargap=0.15)
    st.plotly_chart(retocar(figura, "GWh al día (media del mes)"), width="stretch")

    st.subheader("Parte renovable de cada mes")
    renovable = (gen[gen["tipo"] == "Renovable"].groupby("mes")["gwh"].sum() / gen.groupby("mes")["gwh"].sum() * 100).reset_index()
    figura = px.line(renovable, x="mes", y="gwh", markers=True, color_discrete_sequence=[AZUL])
    figura.update_traces(hovertemplate="%{y:.0f} %<extra></extra>")
    figura.update_yaxes(range=[0, 100])
    st.plotly_chart(retocar(figura, "% de la generación", alto=300), width="stretch")


# ── 6 · Pestaña «Temperatura» ─────────────────────────────────────────────────
with pestaña_temperatura:
    st.subheader("Temperatura y demanda: cada punto es un día")
    correlacion = en_periodo["demanda_gwh"].corr(en_periodo["t_med"])
    st.caption(f"La correlación es {correlacion:.2f}".replace(".", ",") + ", casi cero, y aun así la relación es clara: tiene forma de U. "
               "Se gasta más con frío y con calor.")

    figura = px.scatter(en_periodo, x="t_med", y="demanda_gwh", color="tipo_dia", opacity=0.6,
                        color_discrete_map={"Laborable": AZUL, "Fin de semana o festivo": NARANJA},
                        category_orders={"tipo_dia": ["Laborable", "Fin de semana o festivo"]},
                        hover_data={"fecha": "|%d/%m/%Y", "t_med": ":.1f", "demanda_gwh": ":.0f", "tipo_dia": False})
    figura = retocar(figura, "GWh al día", alto=460)
    figura.update_layout(xaxis_title="Temperatura media del día (°C)", hovermode="closest")
    figura.update_xaxes(tickformat=None)          # aquí el eje horizontal son grados, no fechas
    st.plotly_chart(figura, width="stretch")


# ── 7 · Pestaña «Predicción» ──────────────────────────────────────────────────
with pestaña_prediccion:
    st.subheader("El modelo frente a la realidad (2026)")
    a, b, c = st.columns(3)
    error_pct = 100 * ((examen["modelo_gwh"] - examen["real_gwh"]).abs() / examen["real_gwh"]).mean()
    a.metric("Error del modelo", f"{error_modelo:.0f} GWh")
    a.caption(f"Un {error_pct:.1f} % de media".replace(".", ","))
    b.metric("Error de «igual que hace 7 días»", f"{error_base:.0f} GWh")
    c.metric("Mejora sobre la línea base", f"{100 * (1 - error_modelo / error_base):.0f} %")

    cuantos = st.select_slider("Días que se muestran", options=[30, 60, 90, 180, len(examen)], value=90,
                               format_func=lambda n: "Todo 2026" if n == len(examen) else f"Últimos {n}")
    trozo = predicciones.tail(cuantos + 1)
    figura = go.Figure()
    figura.add_scatter(x=trozo["fecha"], y=trozo["real_gwh"], name="Demanda real", mode="lines", line=dict(color=AZUL, width=2.5))
    figura.add_scatter(x=trozo["fecha"], y=trozo["modelo_gwh"], name="Predicción del modelo", mode="lines",
                       line=dict(color=NARANJA, width=2, dash="dash"))
    figura.add_scatter(x=[siguiente["fecha"]], y=[siguiente["modelo_gwh"]], name="Día que predecimos", mode="markers",
                       marker=dict(color=NARANJA, size=12, line=dict(color="white", width=2)))
    figura.update_traces(hovertemplate="%{y:.0f} GWh")
    st.plotly_chart(retocar(figura, "GWh al día"), width="stretch")

    st.subheader("Los días en que más falla")
    fallos = examen.assign(fallo=examen["modelo_gwh"] - examen["real_gwh"])
    fallos = fallos.reindex(fallos["fallo"].abs().sort_values(ascending=False).index).head(8)
    fallos["dia"] = fallos["fecha"].dt.dayofweek.map(dict(enumerate(DIAS)))
    st.dataframe(fallos[["fecha", "dia", "real_gwh", "modelo_gwh", "fallo"]], hide_index=True, width="stretch", column_config={
        "fecha": st.column_config.DateColumn("Fecha", format="DD/MM/YYYY"),
        "dia": "Día",
        "real_gwh": st.column_config.NumberColumn("Real (GWh)", format="%.0f"),
        "modelo_gwh": st.column_config.NumberColumn("Predicción (GWh)", format="%.0f"),
        "fallo": st.column_config.NumberColumn("Fallo (GWh)", format="%+.0f"),
    })
    st.caption("Casi todos caen junto a un festivo, en Semana Santa o en un festivo de fin de semana: al modelo le falta calendario.")

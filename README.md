# Prueba individual · Sesión 03

Análisis de datos del sistema eléctrico español con **Python (pandas)** y **SQL (SQLite)**.

## Contenido

Este repositorio desarrolla las partes A, B y D del enunciado:
- **A · pandas:** demanda superior a 800 GWh, comparación entre días laborables y de descanso, y análisis mensual.
- **B · SQL:** días más calurosos, generación fotovoltaica y días de lluvia por ciudad. Incluye también el reto opcional con `LAG()`.
- **D · Reflexión:** decisiones metodológicas, resultado principal, limitaciones y declaración del uso de IA.

La parte C (Excel/Power BI) no forma parte del alcance de este trabajo.

## Estructura

```text
PRUEBA-INDIVIDUAL/
├── datos/
│   ├── crudo/                  # JSON de REE, meteorología y festivos
│   ├── electricidad.db         # Base de datos SQLite para la parte B
│   └── electricidad_para_panel.xlsx
├── docs/
│   └── Prueba_individual_Sesion_03.pdf
├── notebooks/
│   └── 01_prueba_individual.ipynb
├── sql/
│   └── consultas.sql
├── README.md
└── requirements.txt
```

## Cómo reproducir el análisis

1. Clona o descarga este repositorio.
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Abre `notebooks/01_prueba_individual.ipynb` con Jupyter.
4. Ejecuta las celdas en orden.
5. Para la parte SQL, abre `electricidad.db` desde la raíz del proyecto y ejecuta las consultas de `sql/consultas.sql` con SQLite.

El notebook utiliza rutas relativas para localizar los datos. La base SQLite contiene las tablas `demanda`, `generacion`, `festivos`, `tiempo`, `ciudades` y `predicciones), además de las vistas `tabla_dias` y `temperatura_nacional`.

## Resultados principales de la parte A

Los ficheros diarios disponibles contienen datos desde el 1 de enero de 2023 hasta el 15 de noviembre de 2026 (1.415 días).

| Año | Días > 800 GWh | Porcentaje de días disponibles |
|---|---:|---:|
| 2023 | 16 | 4,38 % |
| 2024 | 10 | 2,73 % |
| 2025 | 25 | 6,85 % |
| 2026 | 64 | 20,06 % |

La demanda media fue menor en los días de descanso en todos los años. La diferencia respecto a los días laborables estuvo entre el 13,55 % y el 14,44 %.

- Mes con mayor demanda media: **julio de 2026 (814,83 GWh/día)**.
- Mes con menor demanda media: **abril de 2023 (610,56 GWh/día)**.

**Precaución:** 2026 es un periodo incompleto. Sus cifras no deben compararse como si fueran un año completo.

## Resultados verificados de la parte B (SQL)

Las tres consultas principales se han ejecutado sobre la base de datos SQLite local. Los resultados son:

### B1. Temperaturas más altas y demanda

| Fecha | Temperatura media | Demanda |
|---|---:|---:|
| 16/08/2025 | 31,81 °C | 712,44 GWh |
| 17/08/2025 | 31,79 °C | 698,79 GWh |
| 23/08/2023 | 31,61 °C | 805,11 GWh |
| 11/08/2025 | 31,49 °C | 770,15 GWh |
| 29/06/2025 | 31,43 °C | 707,45 GWh |

Solo uno de estos cinco días superó los 800 GWh. Esto muestra que una temperatura muy alta no implica necesariamente que la demanda diaria sea también una de las más altas.

### B2. Generación fotovoltaica

| Año | Días disponibles | Solar fotovoltaica (TWh) | Generación total (TWh) | Peso solar |
|---|---:|---:|---:|---:|
| 2023 | 365 | 37,454 | 263,612 | 14,21 % |
| 2024 | 366 | 44,599 | 262,435 | 16,99 % |
| 2025 | 365 | 50,292 | 272,405 | 18,46 % |
| 2026 | 319 | 55,410 | 247,367 | 22,40 % |

La participación de la fotovoltaica aumenta en los años analizados. En 2026 alcanza el 22,40 % de la generación registrada hasta el último día disponible. **No es una cifra anual completa**: solo hay 319 días de datos.

El total se calcula sumando las tecnologías registradas en la tabla `generacion`; la fotovoltaica se identifica mediante el valor `Solar fotovoltaica`. La conversión de GWh a TWh se realiza dividiendo entre 1.000.

### B3. Días con al menos 1 mm de lluvia

| Ciudad | Días de lluvia |
|---|---:|
| Bilbao | 611 |
| Barcelona | 350 |
| Madrid | 305 |
| Zaragoza | 269 |
| Sevilla | 239 |
| Valencia | 218 |

Bilbao registra más días con al menos 1 mm de precipitación y Valencia menos, dentro del periodo disponible en la base de datos.

## Fuentes y decisiones

- Demanda y generación: ficheros JSON de Red Eléctrica incluidos en `datos/crudo/`.
- Meteorología: fichero `tiempo_ciudades.json`.
- Festivos: `festivos_nacionales.csv`.
- En A2 se consideran descanso los sábados, domingos y festivos nacionales del fichero. No se han añadido festivos autonómicos ni locales.
- Las unidades de demanda y generación se convierten explícitamente: MWh a GWh dividiendo entre 1.000; GWh a TWh dividiendo entre 1.000.
- En B3, un día se considera lluvioso cuando la precipitación registrada es igual o superior a 1 mm.

## Limitaciones

- Los datos de 2026 llegan hasta el 15 de noviembre, por lo que no representan un año completo.
- En A2 solo se incluyen festivos nacionales; no se incorporan festivos autonómicos o locales.
- B1 describe los cinco días más calurosos y su demanda, pero no demuestra por sí solo una relación causal entre temperatura y consumo.
- Los recuentos de lluvia describen el periodo disponible en la base de datos y no deben interpretarse como una climatología de largo plazo.

## Uso de IA

Se ha utilizado IA como apoyo para estructurar el notebook, redactar explicaciones y revisar consultas SQL. Las consultas SQL de B1, B2 y B3 se han ejecutado en la base de datos local y sus resultados se han incorporado al README. También se han comprobado los nombres de las tablas y columnas mediante SQLite.

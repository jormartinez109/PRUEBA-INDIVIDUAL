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
│   ├── electricidad.db        # Base de datos SQLite para la parte B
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
5. Comprueba los resultados de las consultas SQL contra `datos/electricidad.db`.

El notebook localiza los datos mediante rutas relativas, por lo que puede ejecutarse desde la raíz del proyecto o desde la carpeta `notebooks/`.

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

## Fuentes y decisiones

- Demanda y generación: ficheros JSON de Red Eléctrica incluidos en `datos/crudo/`.
- Meteorología: fichero `tiempo_ciudades.json`.
- Festivos: `festivos_nacionales.csv`.
- En A2 se consideran descanso los sábados, domingos y festivos nacionales del fichero. No se han añadido festivos autonómicos ni locales.
- Las unidades de demanda y generación se convierten explícitamente: MWh a GWh dividiendo entre 1.000; GWh a TWh dividiendo entre 1.000.

## Estado de verificación

Los cálculos de la parte A se han obtenido a partir de los ficheros originales y se incluyen con sus resultados en el notebook. Las consultas de la parte B están preparadas en el notebook y en `sql/consultas.sql` para ejecutarse sobre la base SQLite del repositorio. Antes de entregar, ejecuta el cuaderno completo y confirma que las consultas devuelven resultados en tu copia local de la base de datos.

## Uso de IA

Se ha utilizado IA como apoyo para estructurar el notebook, redactar explicaciones y revisar consultas. Los resultados numéricos de la parte A se han contrastado directamente con los ficheros de origen. Las consultas SQL deben ejecutarse localmente y sus salidas comprobarse sobre la base de datos incluida.

# Análisis de la demanda eléctrica en España

**Prueba individual · Sesión 03**  
**Alumno:** Jorge Martínez  
**Curso:** Career TechHUB · Cruz Roja × Upgrade Hub

Análisis de la demanda eléctrica diaria en España con **Python (pandas)** y consultas **SQL (SQLite)**.

![Días con demanda superior a 800 GWh por año](docs/img/dias-superiores-800.svg)

*En 2026 se registraron 64 días por encima de 800 GWh, pero el conjunto de datos solo llega al 15 de noviembre.*

## Resultados principales

### Parte A · pandas

- **115 días** superaron los 800 GWh: 16 en 2023, 10 en 2024, 25 en 2025 y 64 en 2026.
- La demanda media fue menor en los días de descanso: un 14,4 % menos en 2023, 13,8 % en 2024, 13,6 % en 2025 y 14,2 % en 2026.
- El máximo mensual fue **julio de 2026 (814,83 GWh/día)** y el mínimo **abril de 2023 (610,56 GWh/día)**.

**Periodo:** del 1 de enero de 2023 al 15 de noviembre de 2026 (1.415 días). El año 2026 está incompleto, por lo que sus cifras no se deben comparar con las de años completos sin indicarlo.

### Parte B · SQL

**B1. Temperaturas más altas:** los cinco días más calurosos fueron 16/08/2025, 17/08/2025, 23/08/2023, 11/08/2025 y 29/06/2025. Solo el 23/08/2023 superó los 800 GWh de demanda. Tres de los cinco días fueron fin de semana y cuatro cayeron en agosto.

**B2. Generación fotovoltaica:**

| Año | Generación solar | Peso sobre el total |
|---|---:|---:|
| 2023 | 37,45 TWh | 14,21 % |
| 2024 | 44,60 TWh | 16,99 % |
| 2025 | 50,29 TWh | 18,46 % |
| 2026* | 55,41 TWh | 22,40 % |

*2026 contiene datos hasta el 15 de noviembre; no es un año completo.*

**B3. Días con al menos 1 mm de lluvia:** Bilbao 611, Barcelona 350, Madrid 305, Zaragoza 269, Sevilla 239 y Valencia 218.

**Reto opcional:** la mayor subida diaria fue el 29/04/2025 (+186,71 GWh), el día posterior al apagón del 28/04/2025. Las siguientes fueron el 07/01/2026 (+168,44 GWh) y el 10/07/2023 (+149,89 GWh).

## Datos utilizados

- `datos/electricidad_para_panel.xlsx`: para la parte A se utiliza la hoja `dias`, que ya contiene la demanda diaria en GWh y las variables de calendario.
- `datos/electricidad.db`: base SQLite utilizada en las consultas de la parte B.
- `datos/crudo/`: archivos originales incluidos en el proyecto.

La parte C (Excel/Power BI) no se evalúa en esta prueba, porque todavía no se había trabajado en clase.

## Cómo ejecutar el proyecto

Necesitas tener Python instalado.

1. Descarga el repositorio desde GitHub o clónalo:
   ```bash
   git clone https://github.com/jormartinez109/PRUEBA-INDIVIDUAL.git
   ```
2. Entra en la carpeta:
   ```bash
   cd PRUEBA-INDIVIDUAL
   ```
3. Instala las dependencias:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Abre Jupyter:
   ```bash
   jupyter notebook
   ```
5. Abre `notebooks/01_prueba_individual.ipynb` y ejecuta todas las celdas en orden.

Las rutas del cuaderno se construyen desde la carpeta del proyecto, por lo que funciona tanto si Jupyter se inicia desde la raíz como desde `notebooks/`.

## Estructura del repositorio

```text
PRUEBA-INDIVIDUAL/
├── datos/
│   ├── crudo/
│   ├── electricidad.db
│   └── electricidad_para_panel.xlsx
├── docs/
│   ├── img/
│   │   └── dias-superiores-800.svg
│   └── Prueba_individual_Sesion_03.pdf
├── notebooks/
│   └── 01_prueba_individual.ipynb
├── sql/
│   └── consultas.sql
├── README.md
└── requirements.txt
```

## Decisiones y limitaciones

- Para la parte A se utiliza la hoja `dias` del Excel, tal como pide el enunciado.
- Se mantiene la clasificación de descanso incluida en esa hoja.
- El periodo de 2026 está incompleto y termina el 15 de noviembre.
- B1 compara los cinco días más calurosos con su demanda; por sí solo no permite afirmar una relación causal entre temperatura y consumo.
- Los recuentos de lluvia describen el periodo disponible en la base de datos, no una climatología de largo plazo.

## Uso de IA

Se ha utilizado IA como apoyo para resolver dudas, revisar el código y mejorar la redacción. Las operaciones y los resultados se han contrastado con los archivos del proyecto. El código y las conclusiones deben poder explicarse línea por línea.

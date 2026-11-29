-- Consultas de la parte B · Prueba individual Sesión 03
-- Ejecutar sobre datos/electricidad.db (SQLite).

-- B1. Cinco días más calurosos y su demanda.
SELECT
    t.fecha,
    ROUND(t.t_med, 2) AS temperatura_media,
    ROUND(d.demanda_gwh, 2) AS demanda_gwh
FROM temperatura_nacional AS t
INNER JOIN demanda AS d ON t.fecha = d.fecha
ORDER BY t.t_med DESC
LIMIT 5;


-- B2. Generación fotovoltaica anual y porcentaje sobre el total.
-- Se excluye la fila agregada "Generación total" del sumatorio de tecnologías
-- para evitar contar la producción dos veces.
WITH resumen_anual AS (
    SELECT
        strftime('%Y', fecha) AS anio,
        SUM(CASE WHEN tecnologia = 'Solar fotovoltaica' THEN gwh ELSE 0 END) AS solar_gwh,
        SUM(CASE WHEN tecnologia <> 'Generación total' THEN gwh ELSE 0 END) AS total_gwh
    FROM generacion
    GROUP BY strftime('%Y', fecha)
)
SELECT
    anio,
    ROUND(solar_gwh / 1000.0, 3) AS solar_twh,
    ROUND(total_gwh / 1000.0, 3) AS generacion_total_twh,
    ROUND(100.0 * solar_gwh / total_gwh, 2) AS porcentaje_solar
FROM resumen_anual
ORDER BY anio;


-- B3. Número de días con al menos 1 mm de lluvia por ciudad.
SELECT
    ciudad,
    COUNT(DISTINCT fecha) AS dias_de_lluvia
FROM tiempo
WHERE lluvia_mm >= 1
GROUP BY ciudad
ORDER BY dias_de_lluvia DESC, ciudad;


-- Reto opcional. Tres mayores subidas de demanda respecto al día anterior.
WITH demanda_anterior AS (
    SELECT
        fecha,
        demanda_gwh,
        LAG(demanda_gwh) OVER (ORDER BY fecha) AS demanda_ayer
    FROM demanda
),
cambios AS (
    SELECT
        fecha,
        demanda_ayer,
        demanda_gwh,
        demanda_gwh - demanda_ayer AS subida_gwh
    FROM demanda_anterior
    WHERE demanda_ayer IS NOT NULL
)
SELECT
    fecha,
    ROUND(demanda_ayer, 2) AS demanda_ayer_gwh,
    ROUND(demanda_gwh, 2) AS demanda_actual_gwh,
    ROUND(subida_gwh, 2) AS subida_gwh
FROM cambios
ORDER BY subida_gwh DESC
LIMIT 3;

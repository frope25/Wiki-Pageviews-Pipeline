{{ config(materialized='table') }}

WITH artikel AS (
    SELECT tanggal_wib, judul, total_dilihat
    FROM {{ ref('mart_top_artikel_harian')}}
)

SELECT 
    hari_ini.tanggal_wib,
    hari_ini.judul,
    hari_ini.total_dilihat,
    COALESCE(kemarin.total_dilihat, 0) AS dilihat_kemarin,
    hari_ini.total_dilihat - COALESCE(kemarin.total_dilihat, 0) AS selisih
FROM artikel as hari_ini
LEFT JOIN artikel AS kemarin
    ON kemarin.judul = hari_ini.judul
    AND kemarin.tanggal_wib = DATE_SUB(hari_ini.tanggal_wib, INTERVAL 1 DAY)
WHERE DATE_SUB(hari_ini.tanggal_wib, INTERVAL 1 DAY)
    IN (SELECT DISTINCT tanggal_wib FROM artikel)

{{ config(materialized='table') }}

WITH hari_lengkap AS (
    SELECT tanggal_wib,
    FROM {{ ref('stg_pageviews') }}
    GROUP BY tanggal_wib
    HAVING COUNT(DISTINCT waktu_utc) = 24
),
harian AS (
    SELECT 
        tanggal_wib,
        judul,
        SUM(jumlah_dilihat) AS total_dilihat
    FROM {{ ref('stg_pageviews') }}
    WHERE tanggal_wib IN (SELECT tanggal_wib FROM hari_lengkap)
        AND JUDUL NOT IN (
            'XNXX', 'XHamster', 'Film_porno', 'XXX_(film)',
            'XVideos', 'Singapore_Pools', 'Toto_Ltd'
            )
    GROUP BY tanggal_wib, judul
)

SELECT 
    tanggal_wib,
    judul,
    total_dilihat,
    RANK() OVER (
        PARTITION BY tanggal_wib
        ORDER BY total_dilihat DESC
    ) AS peringkat
FROM harian
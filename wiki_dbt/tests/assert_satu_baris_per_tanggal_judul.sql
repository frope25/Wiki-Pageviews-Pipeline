SELECT 
    tanggal_wib,
    judul
FROM {{ ref('mart_top_artikel_harian')}}
GROUP BY tanggal_wib, judul
HAVING COUNT(*) > 1
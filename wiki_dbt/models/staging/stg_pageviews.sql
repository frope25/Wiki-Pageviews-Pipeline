SELECT judul, jumlah_dilihat, waktu_utc,
    DATE(waktu_utc, 'Asia/Jakarta') AS tanggal_wib
FROM {{source('wiki_raw', 'pageviews')}}
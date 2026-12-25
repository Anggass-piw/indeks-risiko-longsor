# indeks-risiko-longsor

Peta indeks risiko longsor dari raster kemiringan lereng, curah hujan, dan jenis tanah dengan pembobotan AHP (disertai consistency ratio).

## Struktur Proyek

```
indeks-risiko-longsor/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── rainfall_soil.csv
│   ├── slope_raster.tif
├── outputs/
│   ├── hazard_class.csv
│   ├── hazard_map.png
├── src/
│   ├── ahp_weighting.py
│   ├── hazard_map.py
│   ├── raster_scoring.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/ahp_weighting.py
python src/hazard_map.py
```

Peta dan tabel kelas tersimpan di `outputs/`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

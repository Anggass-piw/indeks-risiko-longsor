# indeks-risiko-longsor

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Peta indeks risiko longsor dari raster kemiringan lereng, curah hujan, dan jenis tanah dengan pembobotan AHP (disertai consistency ratio).

![Preview indeks-risiko-longsor](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).

"""Skoring raster faktor risiko longsor dan overlay terboboti."""
import numpy as np
import pandas as pd
from pathlib import Path
from PIL import Image
from ahp_weighting import ahp_weights

ROOT = Path(__file__).resolve().parents[1]
SOIL_SCORE = {"pasir": 0.35, "lempung": 0.55, "lanau": 0.75, "liat": 0.95}


def minmax(a):
    a = np.asarray(a, dtype=float)
    return (a - a.min()) / (a.max() - a.min() + 1e-9)


def load_layers():
    slope = np.array(Image.open(ROOT / "data/slope_raster.tif"), dtype=float)
    df = pd.read_csv(ROOT / "data/rainfall_soil.csv")
    ny, nx = slope.shape
    rain = np.zeros((ny, nx)); soil = np.zeros((ny, nx))
    rain[df["row"], df["col"]] = df["rainfall_mm"]
    soil[df["row"], df["col"]] = df["soil_type"].map(SOIL_SCORE).fillna(0.5)
    return slope, rain, soil


def score_raster():
    slope, rain, soil = load_layers()
    weights, cr = ahp_weights()
    s_slope = minmax(slope)
    s_rain = minmax(rain)
    s_soil = minmax(soil)
    hazard = weights[0] * s_slope + weights[1] * s_rain + weights[2] * s_soil
    hazard = (hazard - hazard.min()) / (hazard.max() - hazard.min() + 1e-9)
    classes = np.digitize(hazard, [0.2, 0.4, 0.6, 0.8])
    labels = ["Sangat Rendah", "Rendah", "Sedang", "Tinggi", "Sangat Tinggi"]
    return {"hazard": hazard, "classes": classes, "class_labels": labels,
            "weights": weights, "cr": cr, "layers": {"slope": s_slope, "rainfall": s_rain, "soil": s_soil}}


if __name__ == "__main__":
    r = score_raster()
    vals, counts = np.unique(r["classes"], return_counts=True)
    print("bobot AHP:", r["weights"].round(3), "| CR:", round(r["cr"], 4))
    print("sebaran kelas:", {r["class_labels"][v]: int(c) for v, c in zip(vals, counts)})

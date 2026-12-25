"""Peta indeks risiko longsor + ekspor tabel kelas."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import ListedColormap
from raster_scoring import score_raster

ROOT = Path(__file__).resolve().parents[1]


def make_map(out=ROOT / "outputs/hazard_map.png", table=ROOT / "outputs/hazard_class.csv"):
    out.parent.mkdir(exist_ok=True)
    r = score_raster()
    fig, axes = plt.subplots(2, 2, figsize=(11, 9))
    axes[0, 0].imshow(r["layers"]["slope"], cmap="terrain"); axes[0, 0].set_title("Skor kemiringan lereng")
    axes[0, 1].imshow(r["layers"]["rainfall"], cmap="Blues"); axes[0, 1].set_title("Skor curah hujan")
    axes[1, 0].imshow(r["layers"]["soil"], cmap="copper"); axes[1, 0].set_title("Skor jenis tanah")
    cmap = ListedColormap(["#2e7d32", "#9ccc65", "#ffeb3b", "#fb8c00", "#c62828"])
    im = axes[1, 1].imshow(r["hazard"], cmap="RdYlGn_r", vmin=0, vmax=1)
    axes[1, 1].contour(r["hazard"], levels=[0.2, 0.4, 0.6, 0.8], colors="black", linewidths=0.5)
    axes[1, 1].set_title("Indeks risiko longsor (0-1)")
    plt.colorbar(im, ax=axes[1, 1], fraction=0.046)
    for ax in axes.ravel():
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("Peta Risiko Longsor - Overlay Terboboti AHP")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    df = pd.DataFrame({"row": np.repeat(np.arange(r["hazard"].shape[0]), r["hazard"].shape[1]),
                       "col": np.tile(np.arange(r["hazard"].shape[1]), r["hazard"].shape[0]),
                       "hazard_score": r["hazard"].ravel().round(4),
                       "class": [r["class_labels"][c] for c in r["classes"].ravel()]})
    df.to_csv(table, index=False)
    return out, table, df


if __name__ == "__main__":
    mp, tb, df = make_map()
    print("peta:", mp); print("tabel:", tb)
    print(df["class"].value_counts().to_string())

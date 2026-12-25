"""Pembobotan AHP untuk kriteria risiko longsor."""
import numpy as np

RI = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}
CRITERIA = ["slope", "rainfall", "soil"]
DEFAULT_MATRIX = np.array([
    [1, 2, 3],
    [1 / 2, 1, 2],
    [1 / 3, 1 / 2, 1],
])


def ahp_weights(matrix=DEFAULT_MATRIX):
    a = np.asarray(matrix, dtype=float)
    vals, vecs = np.linalg.eig(a)
    k = int(np.argmax(vals.real))
    w = vecs[:, k].real
    w = w / w.sum()
    n = a.shape[0]
    ci = (vals[k].real - n) / (n - 1) if n > 1 else 0.0
    cr = ci / RI[n] if RI.get(n, 0) > 0 else 0.0
    return w, float(cr)


if __name__ == "__main__":
    w, cr = ahp_weights()
    print("bobot:", dict(zip(CRITERIA, w.round(4))))
    print("consistency ratio:", round(cr, 4), "->", "konsisten" if cr < 0.1 else "tidak konsisten")

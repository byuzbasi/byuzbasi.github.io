"""Bölüm 13. Aynı matris için her rankın hata ve saklama maliyetini ölçer."""
import json
from pathlib import Path

import numpy as np


def hata_tablosu(A):
    m, n = A.shape
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    olcek = np.linalg.norm(A, "fro")
    satirlar = []
    for k in range(len(s) + 1):
        Ak = (U[:, :k] * s[:k]) @ Vt[:k, :]
        E = A - Ak
        hata = np.linalg.norm(E, "fro")
        kuyruk = np.linalg.norm(s[k:])
        # Tam rankta kuyruk boştur, doğrudan ölçümde yuvarlama artığı kalır.
        assert abs(hata - kuyruk) <= 1e-12 * olcek
        satirlar.append((k, s[k] if k < len(s) else 0.0, hata,
                         100 * hata / olcek if olcek else np.nan,
                         np.max(np.abs(E)), k * (m + n + 1)))
    return satirlar


def rapor(A, ad, birim, piksel_hedefi=False):
    satirlar = hata_tablosu(A)
    print(f"\n{ad} ({birim})")
    print(" k    spektral   Frobenius    göreli %   en büyük    sayı")
    for k, spektral, hata, yuzde, en_buyuk, sayi in satirlar:
        print(f"{k:2d} {spektral:11.6g} {hata:11.6g} {yuzde:10.6g}"
              f" {en_buyuk:10.6g} {sayi:7d}")
    for hedef in (1, 3, 10):
        ilk = next((k for k, _, _, yuzde, _, _ in satirlar if yuzde <= hedef), None)
        if ilk is not None:
            print(f"Göreli Frobenius hatası en çok %{hedef}: ilk k = {ilk}")
    if piksel_hedefi:
        ilk = next(k for k, _, _, _, tepe, _ in satirlar if tepe <= 1)
        print(f"Her pikselde mutlak hata en çok 1 °C: ilk k = {ilk}")


if __name__ == "__main__":
    veriler = Path(__file__).resolve().parents[1] / "veriler"
    ornekler = json.loads((veriler / "bolum-13.json").read_text(encoding="utf-8"))["ornekler"]
    sicaklik = np.asarray(ornekler["sentetik_termal_goruntu"]["image_celsius"])
    rapor(sicaklik, "Termal görüntü", "°C", piksel_hedefi=True)

    olcumler = np.loadtxt(veriler / "bolum-13-kopru-sensorleri.csv", delimiter=",", skiprows=1)
    X = olcumler[:, 1:]  # İlk sütun gözlem numarasıdır.
    rapor(X - X.mean(axis=0), "Merkezlenmiş köprü ölçümleri", "mikrogerinim")

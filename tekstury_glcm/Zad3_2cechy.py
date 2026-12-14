import os
import numpy as np
import pandas as pd
from PIL import Image
from skimage.feature import graycomatrix, graycoprops

folder_skryptu = os.path.dirname(os.path.abspath(__file__))
folder_probek = os.path.join(folder_skryptu, "samples")
plik_csv = os.path.join(folder_skryptu, "texture_features.csv")

odleglosci = [1, 3, 5]
katy_stopnie = [0, 45, 90, 135]
katy_radiany = [np.deg2rad(k) for k in katy_stopnie]
cechy = ["dissimilarity", "correlation", "contrast", "energy", "homogeneity", "ASM"]
poziomy = 64

dane = []

for kategoria in os.listdir(folder_probek):
    sciezka_kategorii = os.path.join(folder_probek, kategoria)
    if not os.path.isdir(sciezka_kategorii):
        continue

    for nazwa_pliku in os.listdir(sciezka_kategorii):
        if not nazwa_pliku.lower().endswith(".png"):
            continue

        sciezka_pliku = os.path.join(sciezka_kategorii, nazwa_pliku)
        obraz_szary = np.array(Image.open(sciezka_pliku).convert("L"), dtype=np.uint8)
        obraz_zredukowany = (obraz_szary // (256 // poziomy)).astype(np.uint8)

        macierz = graycomatrix(
            obraz_zredukowany,
            distances=odleglosci,
            angles=katy_radiany,
            levels=poziomy,
            symmetric=True,
            normed=True
        )

        wiersz = {}
        for cecha in cechy:
            wartosci = graycoprops(macierz, cecha)
            for i, d in enumerate(odleglosci):
                for j, kat in enumerate(katy_stopnie):
                    wiersz[f"{cecha}_d{d}_k{kat}"] = wartosci[i, j]

        wiersz["kategoria"] = kategoria
        dane.append(wiersz)

tabela = pd.DataFrame(dane)
tabela.to_csv(plik_csv, index=False)
print(f"Zapisano {len(tabela)} próbek do pliku texture_features.csv")
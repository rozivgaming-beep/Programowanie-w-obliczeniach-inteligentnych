import os
from PIL import Image


def wytnij_probki(folder_wejsciowy, folder_wyjsciowy, rozmiar_probki=128, rozmiar_obrazu=None):
    for kategoria in os.listdir(folder_wejsciowy):
        sciezka_kategorii = os.path.join(folder_wejsciowy, kategoria)
        if not os.path.isdir(sciezka_kategorii):
            continue

        folder_zapisu = os.path.join(folder_wyjsciowy, kategoria)
        os.makedirs(folder_zapisu, exist_ok=True)
        licznik = 0

        for nazwa_pliku in os.listdir(sciezka_kategorii):
            if not nazwa_pliku.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            sciezka_pliku = os.path.join(sciezka_kategorii, nazwa_pliku)
            obraz = Image.open(sciezka_pliku).convert("RGB")

            if rozmiar_obrazu is not None:
                obraz = obraz.resize(rozmiar_obrazu)

            szerokosc, wysokosc = obraz.size

            for y in range(0, wysokosc - rozmiar_probki + 1, rozmiar_probki):
                for x in range(0, szerokosc - rozmiar_probki + 1, rozmiar_probki):
                    fragment = obraz.crop((x, y, x + rozmiar_probki, y + rozmiar_probki))
                    nazwa_probki = f"{kategoria}_{licznik}.png"
                    fragment.save(os.path.join(folder_zapisu, nazwa_probki))
                    licznik += 1

        print(f"{kategoria}: zapisano {licznik} próbek")


folder_skryptu = os.path.dirname(os.path.abspath(__file__))
wytnij_probki(
    os.path.join(folder_skryptu, "raw_images"),
    os.path.join(folder_skryptu, "samples"),
    rozmiar_probki=128,
    rozmiar_obrazu=None
)
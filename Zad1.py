import numpy as np


def pozioma(n, szer, dlug):
    x = np.random.uniform(0, szer, n)
    y = np.random.uniform(0, dlug, n)
    z = np.zeros(n)
    return np.column_stack((x, y, z))


def pionowa(n, szer, wys):
    x = np.random.uniform(0, szer, n)
    y = np.zeros(n)
    z = np.random.uniform(0, wys, n)
    return np.column_stack((x, y, z))


def cylinder(n, r, wys):
    kat = np.random.uniform(0, 2 * np.pi, n)
    x = r * np.cos(kat)
    y = r * np.sin(kat)
    z = np.random.uniform(0, wys, n)
    return np.column_stack((x, y, z))


def zapisz(nazwa, punkty):
    np.savetxt(nazwa, punkty, fmt="%.4f")


# Generowanie chmur (liczba punktów + wymiary)
chmura_a = pozioma(5000, 10, 5)
chmura_b = pionowa(5000, 10, 4)
chmura_c = cylinder(5000, 3, 8)

# Zapis do plików .xyz
zapisz("pozioma.xyz", chmura_a)
zapisz("pionowa.xyz", chmura_b)
zapisz("cylinder.xyz", chmura_c)
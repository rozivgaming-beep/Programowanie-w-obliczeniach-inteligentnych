import csv
import numpy as np
from sklearn.cluster import KMeans, DBSCAN
import pyransac3d as pyrsc

def generuj_chmury(plik):
    n = 1500

    x = np.random.uniform(0, 6, n)
    y = np.random.uniform(0, 6, n)
    z = np.zeros(n)
    pozioma = np.column_stack((x, y, z))

    x = np.full(n, 15.0)
    y = np.random.uniform(0, 6, n)
    z = np.random.uniform(0, 6, n)
    pionowa = np.column_stack((x, y, z))

    kat = np.random.uniform(0, 2 * np.pi, n)
    x = 3 + 3 * np.cos(kat)
    y = 20 + 3 * np.sin(kat)
    z = np.random.uniform(0, 6, n)
    walec = np.column_stack((x, y, z))

    calosc = np.vstack((pozioma, pionowa, walec))
    np.savetxt(plik, calosc, fmt="%.4f")

#zad 2
def wczytaj_dane(plik):
    punkty = []
    with open(plik, "r") as f:
        for linia in csv.reader(f, delimiter=" "):
            if linia:
                punkty.append([float(linia[0]), float(linia[1]), float(linia[2])])
    return np.array(punkty)

#zad 1
def ransac(punkty, iteracje=200, prog=0.05):
    best_w = None
    best_d = 0
    max_pkt = 0

    for _ in range(iteracje):
        los = np.random.choice(len(punkty), 3, replace=False)
        A, B, C = punkty[los]

        w = np.cross(A - C, B - C)
        dl = np.linalg.norm(w)
        if dl == 0:
            continue

        w = w / dl
        d = -np.sum(w * C)

        odl = np.abs(punkty[:, 0] * w[0] + punkty[:, 1] * w[1] + punkty[:, 2] * w[2] + d)
        ile_ok = np.sum(odl < prog)

        if ile_ok > max_pkt:
            max_pkt = ile_ok
            best_w = w
            best_d = d

    return best_w, best_d

#zad 4
def sprawdz_chmure(punkty, w, d):
    srednia = np.mean(np.abs(punkty[:, 0] * w[0] + punkty[:, 1] * w[1] + punkty[:, 2] * w[2] + d))
    kat_z = np.degrees(np.arccos(min(abs(w[2]), 1.0)))

    print(f"wektor normalny: [{w[0]:.3f}, {w[1]:.3f}, {w[2]:.3f}], sr. odleglosc: {srednia:.4f}")

    if srednia > 0.15:
        print("nie jest plaszczyzna (cylinder)")
    elif kat_z < 10:
        print("plaszczyzna pozioma")
    elif kat_z > 80:
        print("plaszczyzna pionowa")
    else:
        print("plaszczyzna ukosna")

generuj_chmury("chmury.xyz")
chmura = wczytaj_dane("chmury.xyz")

#zad 3 i 4
print("K-means + wlasny RANSAC:")
km = KMeans(n_clusters=3, n_init=10)
km.fit(chmura)

for nr in range(3):
    klaster = chmura[km.labels_ == nr]
    print(f"\nKlaster {nr} ({len(klaster)} pkt):")
    w, d = ransac(klaster)
    sprawdz_chmure(klaster, w, d)

#zad 6 - DBSCAN + pyransac3d
print("\nDBSCAN + pyransac3d:")
db = DBSCAN(eps=1.5, min_samples=5)
db.fit(chmura)

for nr in set(db.labels_):
    if nr == -1:
        continue
    klaster = chmura[db.labels_ == nr]
    print(f"\nKlaster {nr} ({len(klaster)} pkt):")
    eq, _ = pyrsc.Plane().fit(klaster, thresh=0.05, maxIteration=200)
    w = np.array(eq[:3])
    dl = np.linalg.norm(w)
    sprawdz_chmure(klaster, w / dl, eq[3] / dl)
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

folder_skryptu = os.path.dirname(os.path.abspath(__file__))
plik_csv = os.path.join(folder_skryptu, "texture_features.csv")

tabela = pd.read_csv(plik_csv)
X = tabela.drop(columns=["kategoria"])
y = tabela["kategoria"]

X_trening, X_test, y_trening, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

skaler = StandardScaler()
X_trening = skaler.fit_transform(X_trening)
X_test = skaler.transform(X_test)

svm = SVC(kernel="rbf")
svm.fit(X_trening, y_trening)
wynik_svm = accuracy_score(y_test, svm.predict(X_test))
print(f"Dokładność SVM: {wynik_svm * 100:.2f}%")

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_trening, y_trening)
wynik_knn = accuracy_score(y_test, knn.predict(X_test))
print(f"Dokładność KNN: {wynik_knn * 100:.2f}%")
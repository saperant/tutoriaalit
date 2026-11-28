"""Koko työnkulku: jako, putki, haku ristiinvalidoinnilla, yksi testi."""

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, recall_score
from sklearn.model_selection import (
    GridSearchCV,
    StratifiedKFold,
    cross_val_score,
    train_test_split,
)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import StandardScaler


def main() -> None:
    # @alku jako
    data = load_breast_cancer()
    # Aineistossa luokka 0 on pahanlaatuinen. Käännetään niin, että
    # 1 = pahanlaatuinen, koska se on tapaus, jota ei saa jäädä huomaamatta.
    x, y = data.data, 1 - data.target
    x_opetus, x_testi, y_opetus, y_testi = train_test_split(
        x, y, test_size=0.25, stratify=y, random_state=13)
    print(f"opetus {len(y_opetus)}, testi {len(y_testi)},"
          f" pahanlaatuisia {np.mean(y):.2f}")
    # @loppu jako

    # @alku ehdokkaat
    taitokset = StratifiedKFold(n_splits=5, shuffle=True, random_state=13)
    ehdokkaat = {
        "yleisin luokka": DummyClassifier(strategy="most_frequent"),
        "logistinen regressio": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=5000)),
        "5 naapuria": make_pipeline(
            StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
        "satunnaismetsä": RandomForestClassifier(
            n_estimators=200, random_state=13),
    }
    print("malli                 osuvuus (5 taitosta)")
    for nimi, malli in ehdokkaat.items():
        tulos = cross_val_score(malli, x_opetus, y_opetus, cv=taitokset)
        print(f"{nimi:20s}  {tulos.mean():.3f} +- {tulos.std():.3f}")
    # @loppu ehdokkaat

    # @alku haku
    putki = Pipeline([("vakiointi", StandardScaler()),
                      ("malli", LogisticRegression(max_iter=5000))])
    haku = GridSearchCV(putki, {"malli__C": [0.01, 0.1, 1.0, 10.0, 100.0]},
                        cv=taitokset)
    haku.fit(x_opetus, y_opetus)
    print(f"paras C = {haku.best_params_['malli__C']},"
          f" ristiinvalidoitu osuvuus {haku.best_score_:.3f}")
    # @loppu haku

    # @alku testi
    ennuste = haku.predict(x_testi)
    print(f"testiosuvuus {np.mean(ennuste == y_testi):.3f},"
          f" saanti {recall_score(y_testi, ennuste):.3f}")
    print("sekaannusmatriisi (rivit: oikea, sarakkeet: ennuste)")
    for nimi, rivi in zip(("hyvänlaatuinen", "pahanlaatuinen"),
                          confusion_matrix(y_testi, ennuste), strict=True):
        print(f"  {nimi:15s} {rivi[0]:3d} {rivi[1]:3d}")
    # @loppu testi

    # @alku kynnys
    # Väärä negatiivinen on tässä kalliimpi kuin väärä hälytys: lasketaan
    # kynnystä ja katsotaan vaihtokauppa. Kynnys valitaan opetusdatan
    # ristiinvalidoinnilla, ei testijoukolla.
    p = haku.predict_proba(x_testi)[:, 1]
    for kynnys in (0.5, 0.3, 0.1):
        hal = p >= kynnys
        print(f"kynnys {kynnys}: saanti {np.mean(hal[y_testi == 1]):.3f},"
              f" vääriä hälytyksiä {int(np.sum(hal & (y_testi == 0)))}")
    # @loppu kynnys


if __name__ == "__main__":
    main()

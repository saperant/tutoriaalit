// C-testipenkki: sama testi int-ytimelle ja tyypitetylle ytimelle.
// Vertailuarvo lasketaan 64-bittisenä, joten se ei vuoda yli.
#include <array>
#include <cstdio>

#include YDIN
#include "vektorit.hpp"

#ifndef W
#define W 12            // int-ytimen näytteet ovat 12-bittisiä
#endif

// Ytimen tyypit sen esittelystä: paluuarvo, näyte ja kerroin.
template <typename Summa, typename Nayte, typename Kerroin>
struct Tyypit {
    using summa = Summa;
    using nayte = Nayte;
    using kerroin = Kerroin;
    Tyypit(Summa (*)(const Nayte*, const Kerroin*)) {}
};
using Ydin = decltype(Tyypit(mac));

// Tasaisesti jakautunut etumerkillinen luku, jossa on bitteja bittiä.
long long satunnainen_luku(vektorit::Satunnainen& satunnainen, int bitteja) {
    long long arvo = 0;
    for (int i = 0; i < bitteja; i += 8)
        arvo = arvo * 256 + satunnainen.vali(0, 255);
    arvo &= (1LL << bitteja) - 1;
    return arvo - ((arvo >> (bitteja - 1)) << bitteja);
}

// @alku testi
int main() {
    vektorit::Tallennin vektorit;
    vektorit::Satunnainen satunnainen(2026);
    int virheita = 0;
    for (int tapaus = 0; tapaus < 6; ++tapaus) {
        std::array<Ydin::nayte, N> x{};
        std::array<Ydin::kerroin, N> c{};
        long long odotettu = 0;
        for (int i = 0; i < N; ++i) {
            // Tapaus 0 on pahin: kaikki arvot tyypin pienimpiä.
            long long xi = tapaus == 0 ? -(1LL << (W - 1))
                                       : satunnainen_luku(satunnainen, W);
            long long ci = tapaus == 0 ? -512
                                       : satunnainen_luku(satunnainen, 10);
            x[i] = static_cast<Ydin::nayte>(xi);
            c[i] = static_cast<Ydin::kerroin>(ci);
            odotettu += xi * ci;
        }
        Ydin::summa saatu = mac(x.data(), c.data());
        if (static_cast<long long>(saatu) != odotettu) {
            std::printf("tapaus %d: %lld, odotettiin %lld\n", tapaus,
                        static_cast<long long>(saatu), odotettu);
            ++virheita;
        }
        vektorit.syote("x", x);
        vektorit.syote("c", c);
        vektorit.paluu(saatu);
        vektorit.tapaus_valmis();
    }
    std::printf("C-simulaatio: %d tapausta, virheitä %d\n",
                vektorit.tapauksia(), virheita);
    return vektorit.tallenna() && virheita == 0 ? 0 : 1;
}
// @loppu testi

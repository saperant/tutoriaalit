// C-testipenkki: ydin viitetoteutusta vastaan, mukana ääriarvot.
#include <array>
#include <cstdio>

#include YDIN
#include "vektorit.hpp"

int main() {
    vektorit::Tallennin vektorit;
    vektorit::Satunnainen satunnainen(2026);
    int virheita = 0;
    for (int tapaus = 0; tapaus < 4; ++tapaus) {
        std::array<uluku<8>, N> r{}, g{}, b{}, y{};
        for (int i = 0; i < N; ++i) {
            // Tapaus 0: kirkkain mahdollinen kuva (suurin välisumma).
            r[i] = tapaus == 0 ? 255 : satunnainen.vali(0, 255);
            g[i] = tapaus == 0 ? 255 : satunnainen.vali(0, 255);
            b[i] = tapaus == 0 ? 255 : satunnainen.vali(0, 255);
        }
        vektorit.syote("y", y);
        luma(r.data(), g.data(), b.data(), y.data());
        for (int i = 0; i < N; ++i) {
            int odotettu = (77 * static_cast<int>(r[i]) +
                            150 * static_cast<int>(g[i]) +
                            29 * static_cast<int>(b[i])) / 256;
            if (y[i] != odotettu) ++virheita;
        }
        vektorit.syote("r", r);
        vektorit.syote("g", g);
        vektorit.syote("b", b);
        vektorit.odotettu("y", y);
        vektorit.tapaus_valmis();
    }
    std::printf("C-simulaatio: %d tapausta, virheitä %d\n",
                vektorit.tapauksia(), virheita);
    return vektorit.tallenna() && virheita == 0 ? 0 : 1;
}

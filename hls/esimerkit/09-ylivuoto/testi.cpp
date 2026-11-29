// C-testipenkki: bittitarkka malli tarkkaa (64-bittistä) summaa vastaan.
// Malli ja RTL katkaisevat samalla tavalla, joten yhteissimulaatio menee
// läpi, vaikka tulos on väärä. Virheen paljastaa vain vertailu tarkkaan
// arvoon.
#include <array>
#include <cstdio>

#include YDIN
#include "vektorit.hpp"

// @alku testi
// Arvo 22-bittisenä kahden komplementin lukuna, C:n omilla tyypeillä.
long long katkaise22(long long arvo) {
    arvo &= (1LL << 22) - 1;
    return arvo >= (1LL << 21) ? arvo - (1LL << 22) : arvo;
}

int main() {
    vektorit::Tallennin vektorit;
    vektorit::Satunnainen satunnainen(7);
    int virheita = 0, ylivuotoja = 0;
    for (int tapaus = 0; tapaus < 6; ++tapaus) {
        std::array<luku<12>, N> x{};
        std::array<luku<10>, N> c{};
        long long tarkka = 0;
        for (int i = 0; i < N; ++i) {
            // Tapaus 0 on pahin, tapaus 1 pieniä arvoja, muut satunnaisia.
            int raja = tapaus == 1 ? 100 : 511;
            x[i] = tapaus == 0 ? -2048
                               : satunnainen.vali(-4 * raja, 4 * raja);
            c[i] = tapaus == 0 ? -512 : satunnainen.vali(-raja, raja);
            tarkka += static_cast<long long>(x[i]) *
                      static_cast<long long>(c[i]);
        }
        luku<22> saatu = mac(x.data(), c.data());
        bool ylivuoto = saatu != tarkka;
        std::printf("tapaus %d: tarkka summa %8lld, ydin %8lld%s\n", tapaus,
                    tarkka, static_cast<long long>(saatu),
                    ylivuoto ? "  ylivuoto" : "");
        ylivuotoja += ylivuoto;
        if (saatu != katkaise22(tarkka)) ++virheita;   // malli itse oikein?
        vektorit.syote("x", x);
        vektorit.syote("c", c);
        vektorit.paluu(saatu);
        vektorit.tapaus_valmis();
    }
    std::printf("C-simulaatio: %d tapausta, ylivuotoja %d, mallin virheitä "
                "%d\n", vektorit.tapauksia(), ylivuotoja, virheita);
    return vektorit.tallenna() && virheita == 0 ? 0 : 1;
}
// @loppu testi

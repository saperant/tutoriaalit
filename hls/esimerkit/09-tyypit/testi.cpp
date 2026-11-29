// C-testipenkki: tyyppisääntöjen tulokset käsin laskettuja arvoja vastaan
// ja sama asia C:n omilla tyypeillä (kokonaislukukorotus).
#include <array>
#include <cstdint>
#include <cstdio>
#include <type_traits>

#include YDIN
#include "vektorit.hpp"

// @alku korotus
// C korottaa int-tyyppiä kapeammat operandit int-tyyppiin ennen laskua.
void korotus() {
    std::uint8_t u = 200, v = 100;
    std::int8_t a = -128;
    std::uint16_t p = 60000;
    static_assert(std::is_same_v<decltype(u + v), int>);
    static_assert(std::is_same_v<decltype(~u), int>);
    std::printf("uint8_t 200 + 100 = %d, sijoitettuna uint8_t:hen %d\n",
                u + v, static_cast<std::uint8_t>(u + v));
    std::printf("~uint8_t(200) = %d, ei 55\n", ~u);
    std::printf("-int8_t(-128) = %d, sijoitettuna int8_t:hen %d\n", -a,
                static_cast<std::int8_t>(-a));
    std::printf("uint8_t 200 << 4 = %d, ei 128\n", u << 4);
    // uint16_t * uint16_t lasketaan int-tyypissä: 60000 * 60000 vuotaa
    // yli, mikä on määrittelemätöntä. Etumerkitön kertolasku on turvassa.
    std::printf("uint16_t 60000 * 60000 = %u (unsigned)\n", 1u * p * p);
}
// @loppu korotus

// @alku testi
int main() {
    korotus();
    // Lausekkeen tyyppi on sama C++-mallissa ja minihls:ssä.
    luku<8> a = 100, b = 100;
    uluku<8> u = 200;
    static_assert(decltype(a + b)::leveys == 9);
    static_assert(decltype(a * b)::leveys == 16);
    static_assert(decltype(a + u)::leveys == 10);
    static_assert(decltype(a + 1)::leveys == 33);   // 1 on 32-bittinen int
    static_assert(decltype(u << 4)::leveys == 8);

    struct Tapaus {
        int a, b, u, v;
        std::array<int, K> odotettu;
    };
    const Tapaus tapaukset[] = {
        {100, 100, 200, 100,
         {200, 10000, 100, 300, -100, -56, 100, 128, 3200, 100}},
        {-128, -128, 3, 200,
         {-256, 16384, -197, -125, 128, 0, 128, 48, 48, -128}},
        {127, 1, 255, 0,
         {128, 127, 255, 382, -127, -128, 127, 240, 4080, 64}},
    };
    vektorit::Tallennin vektorit;
    int virheita = 0;
    for (const Tapaus& t : tapaukset) {
        std::array<luku<20>, K> y{};
        tyypit(t.a, t.b, t.u, t.v, y.data());
        std::printf("a=%d b=%d u=%d v=%d:", t.a, t.b, t.u, t.v);
        for (int i = 0; i < K; ++i) {
            std::printf(" %d", static_cast<int>(y[i]));
            if (y[i] != t.odotettu[i]) ++virheita;
        }
        std::printf("\n");
        vektorit.syote("a", luku<8>(t.a));
        vektorit.syote("b", luku<8>(t.b));
        vektorit.syote("u", uluku<8>(t.u));
        vektorit.syote("v", uluku<8>(t.v));
        vektorit.syote("y", std::array<luku<20>, K>{});
        vektorit.odotettu("y", y);
        vektorit.tapaus_valmis();
    }
    std::printf("C-simulaatio: %d tapausta, virheitä %d\n",
                vektorit.tapauksia(), virheita);
    return vektorit.tallenna() && virheita == 0 ? 0 : 1;
}
// @loppu testi

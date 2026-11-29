// Mielivaltaisen levyiset kokonaisluvut C-simulaatiota varten.
//
//   luku<N>    etumerkillinen N-bittinen luku (kahden komplementti)
//   uluku<N>   etumerkitön N-bittinen luku
//
// Vastaavat Vitis HLS:n tyyppejä ap_int<N> ja ap_uint<N> sekä Catapultin
// tyyppejä ac_int<N, true> ja ac_int<N, false>. Säännöt ovat samat kuin
// minihls:n tiedostossa minihls/tyypit.py: laskutoimituksen tulos on niin
// leveä, ettei se vuoda yli, ja arvo katkeaa vasta, kun se sijoitetaan
// kapeampaan tyyppiin. Leveys on enintään 64 bittiä.
#pragma once
#include <algorithm>
#include <concepts>
#include <cstdint>
#include <type_traits>

namespace hls {

using Laaja = __int128;     // välitulokset: 64-bittisten summa ja tulo

// Tyyppi arvona: käännösaikaiset säännöt laskevat näillä.
struct Muoto {
    int leveys;
    bool etumerkki;
};

constexpr Laaja pienin(Muoto t) {
    return t.etumerkki ? -(Laaja{1} << (t.leveys - 1)) : Laaja{0};
}
constexpr Laaja suurin(Muoto t) {
    return (Laaja{1} << (t.leveys - (t.etumerkki ? 1 : 0))) - 1;
}
constexpr int bitteja(Laaja x) {            // ei-negatiivisen luvun pituus
    int n = 0;
    for (; x > 0; x >>= 1) ++n;
    return n;
}

// @alku saannot
// Kapein tyyppi, johon jokainen välin [ala, yla] arvo mahtuu.
constexpr Muoto kapein(Laaja ala, Laaja yla) {
    if (ala >= 0) return {std::max(1, bitteja(yla)), false};
    return {std::max(bitteja(~ala), bitteja(yla)) + 1, true};
}
constexpr Muoto summa(Muoto a, Muoto b) {
    return kapein(pienin(a) + pienin(b), suurin(a) + suurin(b));
}
constexpr Muoto erotus(Muoto a, Muoto b) {
    return kapein(pienin(a) - suurin(b), suurin(a) - pienin(b));
}
constexpr Muoto tulo(Muoto a, Muoto b) {
    if (a.leveys + b.leveys > 66) return {a.leveys + b.leveys, true};
    const Laaja t[] = {pienin(a) * pienin(b), pienin(a) * suurin(b),
                       suurin(a) * pienin(b), suurin(a) * suurin(b)};
    return kapein(*std::min_element(t, t + 4), *std::max_element(t, t + 4));
}
constexpr Muoto yhteinen(Muoto a, Muoto b) {    // & | ^
    const bool e = a.etumerkki || b.etumerkki;
    return {std::max(a.leveys + (e && !a.etumerkki ? 1 : 0),
                     b.leveys + (e && !b.etumerkki ? 1 : 0)), e};
}
// @loppu saannot

// @alku luokka
template <int N, bool E>
class Luku {
    static_assert(N >= 1 && N <= 64,
                  "leveys on 1 ... 64 bittiä: lisää muunnos");

public:
    static constexpr int leveys = N;
    static constexpr bool etumerkki = E;

    constexpr Luku() = default;
    // Muunnos katkaisee ylimmät bitit pois (tai laajentaa etumerkin).
    template <std::integral T>
    constexpr Luku(T x) : arvo_(sovita(x)) {}
    template <int M, bool F>
    constexpr Luku(Luku<M, F> x) : arvo_(sovita(x.arvo())) {}

    // Välitulos (tarkka arvo) tähän tyyppiin katkaistuna.
    static constexpr Luku arvosta(Laaja x) {
        Luku tulos;
        tulos.arvo_ = sovita(x);
        return tulos;
    }

    constexpr Laaja arvo() const { return arvo_; }
    constexpr operator long long() const {
        return static_cast<long long>(arvo_);
    }
    // Bittikuvio testivektoreita varten.
    constexpr std::uint64_t bitit() const {
        return static_cast<std::uint64_t>(arvo_) & maski();
    }

    template <typename T> constexpr Luku& operator+=(T x) {
        return *this = *this + x;
    }
    template <typename T> constexpr Luku& operator-=(T x) {
        return *this = *this - x;
    }
    template <typename T> constexpr Luku& operator*=(T x) {
        return *this = *this * x;
    }

private:
    static constexpr std::uint64_t maski() {
        return N == 64 ? ~std::uint64_t{0} : (std::uint64_t{1} << N) - 1;
    }
    static constexpr Laaja sovita(Laaja x) {
        const std::uint64_t b = static_cast<std::uint64_t>(x) & maski();
        if (E && (b >> (N - 1)) != 0) return Laaja{b} - (Laaja{1} << N);
        return Laaja{b};
    }
    Laaja arvo_ = 0;
};
// @loppu luokka

template <int N, bool E>
constexpr Muoto muoto(const Luku<N, E>&) { return {N, E}; }
// C:n kokonaisluku operandina: int on 32-bittinen etumerkillinen luku,
// ja sitä kapeammat tyypit (bool, char, short) korotetaan int-tyyppiin.
template <std::integral T>
constexpr Muoto muoto(T) {
    if (sizeof(T) < sizeof(int)) return {32, true};
    return {static_cast<int>(8 * sizeof(T)), std::is_signed_v<T>};
}
template <int N, bool E>
constexpr Laaja arvo(const Luku<N, E>& x) { return x.arvo(); }
template <std::integral T>
constexpr Laaja arvo(T x) { return x; }

template <typename T>
struct OnLuku : std::false_type {};
template <int N, bool E>
struct OnLuku<Luku<N, E>> : std::true_type {};
// Operandipari, jossa ainakin toinen on Luku ja toinen Luku tai C:n luku.
template <typename A, typename B>
concept Pari = (OnLuku<A>::value || OnLuku<B>::value) &&
               (OnLuku<A>::value || std::integral<A>) &&
               (OnLuku<B>::value || std::integral<B>);

// @alku operaatiot
// Tuloksen tyyppi lasketaan operandien tyypeistä käännösaikana.
template <typename A, typename B>
    requires Pari<A, B>
constexpr auto operator+(A a, B b) {
    constexpr Muoto m = summa(muoto(A{}), muoto(B{}));
    return Luku<m.leveys, m.etumerkki>::arvosta(arvo(a) + arvo(b));
}
template <typename A, typename B>
    requires Pari<A, B>
constexpr auto operator-(A a, B b) {
    constexpr Muoto m = erotus(muoto(A{}), muoto(B{}));
    return Luku<m.leveys, m.etumerkki>::arvosta(arvo(a) - arvo(b));
}
template <typename A, typename B>
    requires Pari<A, B>
constexpr auto operator*(A a, B b) {
    constexpr Muoto m = tulo(muoto(A{}), muoto(B{}));
    return Luku<m.leveys, m.etumerkki>::arvosta(arvo(a) * arvo(b));
}
// @loppu operaatiot

#define HLS_BITTIOPERAATIO(op)                                       \
    template <typename A, typename B>                                \
        requires Pari<A, B>                                          \
    constexpr auto operator op(A a, B b) {                           \
        constexpr Muoto m = yhteinen(muoto(A{}), muoto(B{}));        \
        return Luku<m.leveys, m.etumerkki>::arvosta(arvo(a) op arvo(b)); \
    }
HLS_BITTIOPERAATIO(&)
HLS_BITTIOPERAATIO(|)
HLS_BITTIOPERAATIO(^)
#undef HLS_BITTIOPERAATIO

#define HLS_VERTAILU(op)                                             \
    template <typename A, typename B>                                \
        requires Pari<A, B>                                          \
    constexpr bool operator op(A a, B b) { return arvo(a) op arvo(b); }
HLS_VERTAILU(<)
HLS_VERTAILU(<=)
HLS_VERTAILU(>)
HLS_VERTAILU(>=)
HLS_VERTAILU(==)
HLS_VERTAILU(!=)
#undef HLS_VERTAILU

// @alku siirrot
// Siirto säilyttää vasemman operandin tyypin: ulos siirtyvät bitit
// katoavat. Määrä on etumerkitön, kuten Verilogissa: negatiivinen tai
// liian suuri määrä työntää kaikki bitit ulos.
template <typename B>
constexpr int siirto(B maara) {
    const Laaja n = arvo(maara);
    return n < 0 || n > 64 ? 64 : static_cast<int>(n);
}
template <int N, bool E, typename B>
    requires Pari<Luku<N, E>, B>
constexpr Luku<N, E> operator<<(Luku<N, E> a, B maara) {
    const int n = siirto(maara);
    return n >= 64 ? Luku<N, E>() : Luku<N, E>(a.bitit() << n);
}
template <int N, bool E, typename B>
    requires Pari<Luku<N, E>, B>
constexpr Luku<N, E> operator>>(Luku<N, E> a, B maara) {
    return Luku<N, E>::arvosta(a.arvo() >> siirto(maara));
}
// @loppu siirrot

template <int N, bool E>
constexpr auto operator-(Luku<N, E> a) {        // -(-128) = 128: bitti lisää
    constexpr Muoto m = kapein(-suurin(Muoto{N, E}), -pienin(Muoto{N, E}));
    return Luku<m.leveys, m.etumerkki>::arvosta(-a.arvo());
}
template <int N, bool E>
constexpr Luku<N, E> operator~(Luku<N, E> a) {
    return Luku<N, E>::arvosta(~a.arvo());
}

}  // namespace hls

template <int N>
using luku = hls::Luku<N, true>;
template <int N>
using uluku = hls::Luku<N, false>;

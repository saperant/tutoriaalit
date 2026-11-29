// Testivektorit C/RTL-yhteissimulaatiota varten.
//
// C-testipenkki kirjaa jokaisen tapauksen syötteet ja odotetut tulokset.
// tallenna() kirjoittaa ne tiedostoihin nimi.in.hex ja nimi.out.hex
// (heksalukuina, yksi rivillä: int 32-bittisenä, luku<N> ja uluku<N>
// N-bittisenä) sekä tapausten määrän tiedostoon tapaukset.hex. minihls:n
// testipenkki lukee samat tiedostot.
#pragma once
#include <concepts>
#include <cstdint>
#include <cstdio>
#include <map>
#include <ranges>
#include <span>
#include <string>
#include <vector>

namespace vektorit {

// Tyyppi, jolla on leveys ja bittikuvio (luku.hpp: luku<N>, uluku<N>).
// Mallien parametreilla on pitkät nimet, koska ytimet määrittelevät
// lyhyitä makroja ennen tätä otsaketta.
template <typename Tyyppi>
concept Levea = requires(const Tyyppi& x) {
    { Tyyppi::leveys } -> std::convertible_to<int>;
    { x.bitit() } -> std::convertible_to<std::uint64_t>;
};

// Yksi arvo tiedostossa: bittikuvio ja heksanumeroiden määrä.
struct Arvo {
    Arvo(int x) : bitit(static_cast<std::uint32_t>(x)), numeroita(8) {}
    template <Levea Tyyppi>
    Arvo(const Tyyppi& x)
        : bitit(x.bitit()), numeroita((Tyyppi::leveys + 3) / 4) {}
    std::uint64_t bitit;
    int numeroita;
};

class Tallennin {
public:
    // @alku tallennin
    void syote(const std::string& nimi, std::span<const int> arvot) {
        lisaa(syotteet_[nimi], arvot);
    }
    void syote(const std::string& nimi, int arvo) {
        syotteet_[nimi].push_back(arvo);
    }
    void odotettu(const std::string& nimi, std::span<const int> arvot) {
        lisaa(odotetut_[nimi], arvot);
    }
    void paluu(int arvo) { odotetut_["paluu"].push_back(arvo); }
    void tapaus_valmis() { ++tapauksia_; }
    // @loppu tallennin

    // Samat kutsut tyypeille luku<N> ja uluku<N>.
    template <std::ranges::contiguous_range Alue>
        requires Levea<std::ranges::range_value_t<Alue>>
    void syote(const std::string& nimi, const Alue& arvot) {
        syotteet_[nimi].insert(syotteet_[nimi].end(), arvot.begin(),
                               arvot.end());
    }
    template <Levea Tyyppi>
    void syote(const std::string& nimi, Tyyppi arvo) {
        syotteet_[nimi].push_back(arvo);
    }
    template <std::ranges::contiguous_range Alue>
        requires Levea<std::ranges::range_value_t<Alue>>
    void odotettu(const std::string& nimi, const Alue& arvot) {
        odotetut_[nimi].insert(odotetut_[nimi].end(), arvot.begin(),
                               arvot.end());
    }
    template <Levea Tyyppi> void paluu(Tyyppi arvo) {
        odotetut_["paluu"].push_back(arvo);
    }

    int tapauksia() const { return tapauksia_; }

    bool tallenna() const {
        bool ok = kirjoita("tapaukset.hex", {tapauksia_});
        for (const auto& [nimi, arvot] : syotteet_)
            ok = kirjoita(nimi + ".in.hex", arvot) && ok;
        for (const auto& [nimi, arvot] : odotetut_)
            ok = kirjoita(nimi + ".out.hex", arvot) && ok;
        return ok;
    }

private:
    static void lisaa(std::vector<Arvo>& kohde, std::span<const int> arvot) {
        kohde.insert(kohde.end(), arvot.begin(), arvot.end());
    }
    static bool kirjoita(const std::string& nimi,
                         const std::vector<Arvo>& arvot) {
        std::FILE* f = std::fopen(nimi.c_str(), "w");
        if (f == nullptr) return false;
        for (const Arvo& arvo : arvot)
            std::fprintf(f, "%0*llx\n", arvo.numeroita,
                         static_cast<unsigned long long>(arvo.bitit));
        return std::fclose(f) == 0;
    }

    std::map<std::string, std::vector<Arvo>> syotteet_, odotetut_;
    int tapauksia_ = 0;
};

// Toistettava näennäissatunnaisluku (xorshift32): sama siemen antaa
// samat testivektorit kaikilla koneilla ja kääntäjillä.
class Satunnainen {
public:
    explicit Satunnainen(std::uint32_t siemen) : tila_(siemen) {}
    int vali(int pienin, int suurin) {
        tila_ ^= tila_ << 13;
        tila_ ^= tila_ >> 17;
        tila_ ^= tila_ << 5;
        auto leveys = static_cast<std::uint32_t>(suurin - pienin + 1);
        return pienin + static_cast<int>(tila_ % leveys);
    }

private:
    std::uint32_t tila_;
};

}  // namespace vektorit

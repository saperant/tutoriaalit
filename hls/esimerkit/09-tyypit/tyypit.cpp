// Tyyppisäännöt: jokainen rivi on yksi sääntö. Tulokset tallennetaan
// 20-bittisinä, joten lausekkeen oma tyyppi näkyy arvossa.
#include "luku.hpp"

// @alku ydin
#define K 10

void tyypit(luku<8> a, luku<8> b, uluku<8> u, uluku<8> v, luku<20> y[K]) {
    y[0] = a + b;               // luku<9>: summa kasvaa bitin
    y[1] = a * b;               // luku<16>: tulon leveys on summa 8 + 8
    y[2] = u - v;               // luku<9>: erotus voi olla negatiivinen
    y[3] = a + u;               // luku<10>: etumerkitön saa etumerkkibitin
    y[4] = -a;                  // luku<9>: -(-128) = 128 ei mahdu 8 bittiin
    y[5] = luku<8>(a + b);      // muunnos katkaisee: jäljelle 8 alinta
    y[6] = uluku<8>(a);         // sama bittikuvio etumerkittömänä
    y[7] = u << 4;              // siirto säilyttää tyypin: bitit katoavat
    y[8] = uluku<12>(u) << 4;   // laajennus ensin, sitten siirto
    y[9] = (a + b) >> 1;        // keskiarvo: välisumma ei vuoda
}
// @loppu ydin

// Pistetulo, jonka summa on mitoitettu väärin: luku<22> riittää yhdelle
// tulolle mutta ei kahdeksan tulon summalle (tarve 25 bittiä).
#include "luku.hpp"

// @alku ydin
#define N 8

luku<22> mac(const luku<12> x[N], const luku<10> c[N]) {
    luku<22> s = 0;
summa:
    for (int i = 0; i < N; i++) {
        s += x[i] * c[i];       // luku<23> katkeaa 22 bittiin
    }
    return s;
}
// @loppu ydin

// Pistetulo tarpeen mukaan mitoitetuilla tyypeillä: W-bittinen näyte,
// 10-bittinen kerroin ja summa, johon kahdeksan tuloa mahtuu varmasti.
#include "luku.hpp"

// @alku ydin
#define N 8
#ifndef W
#define W 12
#endif

luku<W + 13> mac(const luku<W> x[N], const luku<10> c[N]) {
    luku<W + 13> s = 0;
summa:
    for (int i = 0; i < N; i++) {
        s += x[i] * c[i];
    }
    return s;
}
// @loppu ydin

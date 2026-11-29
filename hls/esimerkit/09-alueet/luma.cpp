// Kirkkaus (luma) kuvan pikseleille. Kertoimet 0,299, 0,587 ja 0,114 on
// kerrottu 256:lla (kiinteä pilkku, kahdeksan murtobittiä).
#include "luku.hpp"

// @alku ydin
#define N 16

void luma(const uluku<8> r[N], const uluku<8> g[N], const uluku<8> b[N],
          uluku<8> y[N]) {
kuva:
    for (int i = 0; i < N; i++) {
        y[i] = (77 * r[i] + 150 * g[i] + 29 * b[i]) >> 8;
    }
}
// @loppu ydin

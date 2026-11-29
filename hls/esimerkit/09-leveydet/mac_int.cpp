// Pistetulo C:n int-tyypeillä: jokainen johto on 32-bittinen, vaikka
// näytteet ovat 12-bittisiä ja kertoimet 10-bittisiä.
// @alku ydin
#define N 8

int mac(const int x[N], const int c[N]) {
    int s = 0;
summa:
    for (int i = 0; i < N; i++) {
        s += x[i] * c[i];
    }
    return s;
}
// @loppu ydin

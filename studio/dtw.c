// banded DTW (symmetric2) between feature sequences A (n x d) and B (m x d); writes the path as pairs
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <float.h>
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb"); int n, m, d, band;
    fread(&n, 4, 1, f); fread(&m, 4, 1, f); fread(&d, 4, 1, f); fread(&band, 4, 1, f);
    float *A = malloc(sizeof(float) * n * d), *B = malloc(sizeof(float) * m * d);
    fread(A, 4, n * d, f); fread(B, 4, m * d, f); fclose(f);
    int W = 2 * band + 1;
    float *D = malloc(sizeof(float) * (size_t)n * W);
    unsigned char *P = malloc((size_t)n * W);
    for (size_t k = 0; k < (size_t)n * W; k++) D[k] = FLT_MAX;
    for (int i = 0; i < n; i++) {
        int c = (int)((double)i * (m - 1) / (n - 1));
        for (int o = -band; o <= band; o++) {
            int j = c + o; if (j < 0 || j >= m) continue;
            float s = 0; for (int k = 0; k < d; k++) { float q = A[i * d + k] - B[j * d + k]; s += q * q; }
            float dist = sqrtf(s);
            float best = FLT_MAX; unsigned char bp = 0;
            if (i == 0 && j == 0) { best = dist; bp = 3; }
            else {
                // predecessor cells
                if (i > 0) { int cp = (int)((double)(i - 1) * (m - 1) / (n - 1));
                    int oo = j - 1 - cp; if (j > 0 && oo >= -band && oo <= band) { float v = D[(size_t)(i - 1) * W + oo + band]; if (v < FLT_MAX && v + 2 * dist < best) { best = v + 2 * dist; bp = 0; } }
                    oo = j - cp; if (oo >= -band && oo <= band) { float v = D[(size_t)(i - 1) * W + oo + band]; if (v < FLT_MAX && v + dist < best) { best = v + dist; bp = 1; } } }
                if (j > 0) { int oo = j - 1 - c; if (oo >= -band && oo <= band) { float v = D[(size_t)i * W + oo + band]; if (v < FLT_MAX && v + dist < best) { best = v + dist; bp = 2; } } }
            }
            D[(size_t)i * W + o + band] = best; P[(size_t)i * W + o + band] = bp;
        }
    }
    // backtrack from (n-1, m-1)
    FILE *g = fopen(argv[2], "w"); int i = n - 1, j = m - 1;
    while (1) {
        fprintf(g, "%d %d\n", i, j);
        if (i == 0 && j == 0) break;
        int c = (int)((double)i * (m - 1) / (n - 1)); int o = j - c;
        if (o < -band || o > band) { fprintf(stderr, "left band at %d %d\n", i, j); break; }
        unsigned char bp = P[(size_t)i * W + o + band];
        if (bp == 0) { i--; j--; } else if (bp == 1) { i--; } else if (bp == 2) { j--; } else break;
    }
    fclose(g); return 0;
}

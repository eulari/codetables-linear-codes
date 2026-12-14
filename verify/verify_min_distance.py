#!/usr/bin/env python3
"""Recompute the minimum distance of codes in ../codes.json by enumerating
all q^k codewords.

Usage:
    python verify_min_distance.py q5_n33_k8_d19 [more ids ...]
    python verify_min_distance.py --max-words 1e10      # every code with q^k <= 1e10
    python verify_min_distance.py --list

Requires Python 3 and numpy. Runtime and memory grow with q^k * n; codes with
q^k above about 1e10 are slow in this simple script (the k = 12..17 codes need
hours to days). For those, run the Magma blocks in ../codes/ instead, or use
GAP/GUAVA.

Element encoding (same as in codes.json and the Magma files):
  GF(5), GF(7): integer c is c mod p.
  GF(8): c = b0 + 2*b1 + 4*b2 stands for b0 + b1*w + b2*w^2, w^3 = w + 1.
  GF(9): c = a + 3*b stands for a + b*i, i^2 = -1.
"""
import itertools
import json
import os
import sys

import numpy as np


def field_tables(q):
    if q in (2, 3, 5, 7):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    elif q == 8:
        def gmul(a, b):
            r = 0
            for i in range(3):
                if (b >> i) & 1:
                    r ^= a << i
            for i in (4, 3):
                if (r >> i) & 1:
                    r ^= 0b1011 << (i - 3)
            return r
        add = [[a ^ b for b in range(8)] for a in range(8)]
        mul = [[gmul(a, b) for b in range(8)] for a in range(8)]
    elif q == 9:
        def parts(c):
            return c % 3, c // 3
        def enc(a, b):
            return (a % 3) + 3 * (b % 3)
        add = [[enc(parts(x)[0] + parts(y)[0], parts(x)[1] + parts(y)[1]) for y in range(9)] for x in range(9)]
        mul = []
        for x in range(9):
            row = []
            for y in range(9):
                a, b = parts(x)
                c, d = parts(y)
                row.append(enc(a * c - b * d, a * d + b * c))
            mul.append(row)
    else:
        raise ValueError(f'GF({q}) not supported')
    return np.array(add, dtype=np.uint8), np.array(mul, dtype=np.uint8)


def min_distance(q, G, chunk_bytes=64 << 20):
    G = np.array(G, dtype=np.uint8)
    k, n = G.shape
    ADD, MUL = field_tables(q)
    # inner block: all combinations of the last m rows, kept in memory
    m = k
    while m > 1 and (q ** m) * n > chunk_bytes:
        m -= 1
    inner = np.zeros((1, n), dtype=np.uint8)
    for j in range(k - m, k):
        scaled = MUL[:, G[j]]                                  # q x n
        inner = ADD[inner[:, None, :], scaled[None, :, :]].reshape(-1, n)
    best, count = n + 1, 0
    outer_rows = G[:k - m]
    for coeffs in itertools.product(range(q), repeat=k - m):
        prefix = np.zeros(n, dtype=np.uint8)
        for c, row in zip(coeffs, outer_rows):
            if c:
                prefix = ADD[prefix, MUL[c, row]]
        words = ADD[inner, prefix[None, :]]
        w = np.count_nonzero(words, axis=1)
        if not any(coeffs):
            w = w[1:]                                          # skip the zero codeword
        mn = int(w.min())
        if mn < best:
            best, count = mn, int((w == mn).sum())
        elif mn == best:
            count += int((w == mn).sum())
    return best, count


def rank(q, G):
    """Rank over GF(q) by Gaussian elimination with the same tables."""
    ADD, MUL = field_tables(q)
    inv = {a: b for a in range(1, q) for b in range(1, q) if MUL[a, b] == 1}
    neg = {a: b for a in range(q) for b in range(q) if ADD[a, b] == 0}
    A = [list(r) for r in G]
    r = 0
    for col in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][col]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        s = inv[A[r][col]]
        A[r] = [int(MUL[s, x]) for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col]:
                f = neg[A[i][col]]
                A[i] = [int(ADD[x, MUL[f, y]]) for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    data = json.load(open(os.path.join(here, '..', 'codes.json'), encoding='utf-8'))
    codes = {c['id']: c for c in data['codes']}
    if not argv or argv[0] == '--list':
        for c in data['codes']:
            print(f"{c['id']:20s} q^k = {float(c['q']) ** c['k']:.2e}")
        return 0
    if argv[0] == '--max-words':
        limit = float(argv[1])
        ids = [c['id'] for c in data['codes'] if float(c['q']) ** c['k'] <= limit]
    else:
        ids = argv
    bad = 0
    for i in ids:
        c = codes[i]
        G = c['generator_matrix']
        assert len(G) == c['k'] and all(len(r) == c['n'] for r in G)
        rk = rank(c['q'], G)
        d, cnt = min_distance(c['q'], G)
        ok = rk == c['k'] and d == c['d'] and (c['min_weight_codewords'] in (None, cnt))
        bad += not ok
        print(f"{i}: rank {rk}, min weight {d}, {cnt} words of that weight; "
              f"claimed d={c['d']}, count={c['min_weight_codewords']} -> {'OK' if ok else 'MISMATCH'}", flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

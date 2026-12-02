import sys
from fractions import Fraction
from heapq import heappush, heappop


class Node:
    __slots__ = ("f", "i")

    def __init__(self, f, i):
        self.f = f
        self.i = i

    def __lt__(self, other):
        return self.f < other.f


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "surrogateescape").split("\n")
    c = int(data[0])
    syms, freqs = [], []
    for k in range(1, c + 1):
        ch, f = data[k].rstrip("\r").rsplit(" ", 1)
        syms.append(ch)
        freqs.append(Fraction(f))

    if c == 1:
        sys.stdout.write(syms[0] + " 0\n")
        return

    left = [-1] * (2 * c - 1)
    right = [-1] * (2 * c - 1)
    w = freqs + [None] * (c - 1)

    pq = []
    for i in sorted(range(c), key=lambda i: syms[i]):   # push leaves in sorted-char order
        heappush(pq, Node(freqs[i], i))

    node = c
    while len(pq) > 1:
        a = heappop(pq).i
        b = heappop(pq).i
        left[node], right[node] = a, b
        w[node] = w[a] + w[b]
        heappush(pq, Node(w[node], node))
        node += 1

    codes = [""] * c
    stack = [(node - 1, "")]
    while stack:
        v, code = stack.pop()
        if v < c:
            codes[v] = code
        else:
            stack.append((right[v], code + "1"))
            stack.append((left[v], code + "0"))

    # out = [syms[i] + " " + codes[i] for i in range(c)]   # table order
    for i in range(c):
        print(syms[i], codes[i])
    # sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8", "surrogateescape"))


main()
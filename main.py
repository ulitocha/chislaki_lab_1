import time
import matplotlib.pyplot as plt

points = [(2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1)]


def count_naive(a, b, c):
    N = 0
    for y in range(0, b):
        r = 1
        for i in range(y):
            r = (a * r) % b
        if r == c:
            N += 1
    return N


def count_fastpow(a, b, c):
    N = 0
    for y in range(0, b):
        r = pow(a, y, b)
        if r == c:
            N += 1
    return N


def count_iter(a, b, c):
    N = 0
    r = 1
    for i in range(0, b):
        if r == c:
            N += 1
        r = (a * r) % b
    return N


for a, b, c in points:
    print(a, b, c, count_naive(a, b, c), count_fastpow(a, b, c), count_iter(a, b, c))


def measure(f, a, b, c):
    start = time.perf_counter()
    f(a, b, c)
    return time.perf_counter() - start


bs = [100, 300, 1000, 3000, 10000]
funcs = [count_naive, count_fastpow, count_iter]
times = {f.__name__: [] for f in funcs}

for b in bs:
    for f in funcs:
        t = measure(f, 2, b, 1)
        times[f.__name__].append(t)
    print(b, times["count_naive"][-1], times["count_fastpow"][-1], times["count_iter"][-1])

for name in times:
    plt.loglog(bs, times[name], "o-", label=name)
plt.xlabel("b")
plt.ylabel("время, с")
plt.legend()
plt.grid(True)
plt.savefig("time.png")

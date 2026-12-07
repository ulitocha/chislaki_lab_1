import time

k = 500


def Y(b):
    return sorted(set(i * (b - 1) // (k - 1) for i in range(k)))


def count_sp_naive(a, b, c):
    N = 0
    for y in Y(b):
        r = 1
        for i in range(y):
            r = (a * r) % b
        if r == c:
            N += 1
    return N


def count_sp_fastpow(a, b, c):
    N = 0
    for y in Y(b):
        if pow(a, y, b) == c:
            N += 1
    return N


def count_sp_iter(a, b, c):
    ys = set(Y(b))
    N = 0
    r = 1
    for y in range(b):
        if y in ys and r == c:
            N += 1
        r = (a * r) % b
    return N


print("Задание 1: проверка совпадения")
ok = True
for b in [2, 3, 7, 50, 100, 499, 500, 501, 1000, 4999, 10000, 100000]:
    for a, c in [(2, 1), (3, 1), (5, 4), (7, 0), (b - 1, 1)]:
        a = a % b
        c = c % b
        n1 = count_sp_naive(a, b, c)
        n2 = count_sp_fastpow(a, b, c)
        n3 = count_sp_iter(a, b, c)
        if not (n1 == n2 == n3):
            ok = False
            print("НЕ СОВПАЛО:", a, b, c, n1, n2, n3)
    print("b =", b, "ok")
print("Все совпали:", ok)


def measure(f, a, b, c):
    start = time.perf_counter()
    f(a, b, c)
    return time.perf_counter() - start


print()
print("Задание 2: время, a = 2, c = 1")
bs = [10**3, 10**5, 10**7, 10**9, 10**12, 10**15]
run_naive = [10**3, 10**5]
run_iter = [10**3, 10**5, 10**7, 10**9]
t_naive = {}
t_fast = {}
t_iter = {}
for b in bs:
    t_fast[b] = measure(count_sp_fastpow, 2, b, 1)
    if b in run_naive:
        t_naive[b] = measure(count_sp_naive, 2, b, 1)
    if b in run_iter:
        t_iter[b] = measure(count_sp_iter, 2, b, 1)

for b in bs:
    if b in t_naive:
        s1 = f"{t_naive[b]:.4f}"
    else:
        s1 = f"не выполнять (~{t_naive[10**5] * b / 10**5:.1e} с)"
    s2 = f"{t_fast[b]:.4f}"
    if b in t_iter:
        s3 = f"{t_iter[b]:.4f}"
    else:
        s3 = f"не выполнять (~{t_iter[10**9] * b / 10**9:.1e} с)"
    print(f"{b:.0e} | {s1} | {s2} | {s3}")


def neighbours(a, b, c):
    result = []
    result.append((a, b, (c + 1) % b, "c+1"))
    result.append((a, b, (c - 1) % b, "c-1"))
    result.append(((a + 1) % b, b, c, "a+1"))
    result.append(((a - 1) % b, b, c, "a-1"))
    result.append((a % (b + 1), b + 1, c % (b + 1), "b+1"))
    result.append((a % (b - 1), b - 1, c % (b - 1), "b-1"))
    return result


def kappa(a, b, c):
    n = count_sp_fastpow(a, b, c)
    best = 0
    best_p2 = None
    for a2, b2, c2, name in neighbours(a, b, c):
        n2 = count_sp_fastpow(a2, b2, c2)
        top = abs(n2 - n) / max(n, 1)
        bottom = max(abs(a2 - a) / max(a, 1), abs(b2 - b) / b, abs(c2 - c) / max(c, 1))
        s = top / bottom
        if s > best:
            best = s
            best_p2 = (name, n2)
    return n, best, best_p2


print()
print("Задание 3: kappa")
for b in [10**6, 10**9, 10**12]:
    for a, c in [(2, 1), (3, 1), (7, 1), (2, 0), (1, 1)]:
        n, k_lab, p2 = kappa(a, b, c)
        print(f"b={b:.0e} a={a} c={c}: N_sp={n} kappa={k_lab:.3g} худшее: {p2}")

print()
print("Задание 4: b = 10^12, c = 1")
b = 10**12
for a in [0, 1, 2, 3, 5, 7, 11, 13, 999, 123456789, b - 1]:
    print("a =", a, "N_sp =", count_sp_fastpow(a, b, 1))

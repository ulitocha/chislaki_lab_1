import matplotlib.pyplot as plt


def N(a, b, c):
    count = 0
    r = 1
    for y in range(b):
        if r == c:
            count += 1
        r = (a * r) % b
    return count


def neighbours(a, b, c):
    result = []
    result.append((a, b, (c + 1) % b, "c+1"))
    result.append((a, b, (c - 1) % b, "c-1"))
    result.append(((a + 1) % b, b, c, "a+1"))
    result.append(((a - 1) % b, b, c, "a-1"))
    for b2, name in [(b + 1, "b+1"), (b - 1, "b-1")]:
        if b2 >= 2:
            result.append((a % b2, b2, c % b2, name))
    return result


def S(p, p2):
    n1 = N(*p)
    n2 = N(*p2)
    top = abs(n2 - n1) / max(n1, 1)
    bottom = max(abs(p2[i] - p[i]) / max(abs(p[i]), 1) for i in range(3))
    if bottom == 0:
        return None
    return top / bottom


def kappa(a, b, c):
    best = 0
    best_p2 = None
    for a2, b2, c2, name in neighbours(a, b, c):
        s = S((a, b, c), (a2, b2, c2))
        if s is not None and s > best:
            best = s
            best_p2 = (a2, b2, c2, name)
    return best, best_p2


print("Задание 1: c -> c+1")
print("a b c N(a,b,c) N(a,b,c+1)")
jumps = []
for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            n1 = N(a, b, c)
            n2 = N(a, b, (c + 1) % b)
            print(a, b, c, n1, n2)
            if n1 != n2:
                jumps.append((abs(n2 - n1), a, b, c, n1, n2))
jumps.sort(reverse=True)
print("Самые большие скачки:")
for d, a, b, c, n1, n2 in jumps[:5]:
    print(f"a={a} b={b} c={c}: N={n1} -> {n2}")

print()
print("Задание 2: какая доля возмущений меняет N и средний |dN|")
for kind in ["c+1", "c-1", "a+1", "a-1", "b+1", "b-1"]:
    changed = 0
    total = 0
    sum_d = 0
    for b in [7, 11, 13, 17]:
        for a in [2, 3, 5]:
            for c in range(b):
                for a2, b2, c2, name in neighbours(a, b, c):
                    if name == kind:
                        d = abs(N(a2, b2, c2) - N(a, b, c))
                        total += 1
                        sum_d += d
                        if d != 0:
                            changed += 1
    print(kind, "доля:", round(changed / total, 2), "средний |dN|:", round(sum_d / total, 2))

print()
print("Задание 3: kappa для 10 точек")
chosen = [(2, 7, 1), (2, 7, 3), (3, 11, 1), (2, 11, 1), (5, 13, 1),
          (3, 17, 0), (0, 7, 0), (1, 10, 1), (6, 7, 1), (2, 13, 2)]
for p in chosen:
    k, p2 = kappa(*p)
    print(p, "N =", N(*p), "kappa =", round(k, 2), "худшее возмущение:", p2)

print()
print("Задание 4: N = 0, а у соседа N > 0")
found = 0
for b in range(5, 20):
    for a in range(2, b):
        for c in range(b):
            if found < 3 and N(a, b, c) == 0:
                for a2, b2, c2, name in neighbours(a, b, c):
                    n2 = N(a2, b2, c2)
                    if n2 > 0:
                        print(f"p=({a},{b},{c}) p'=({a2},{b2},{c2}) [{name}] N(p)=0 N(p')={n2}",
                              "S =", round(S((a, b, c), (a2, b2, c2)), 2))
                        found += 1
                        break

print()
print("Задание 5: все точки при b <= 50")
all_n = []
zero = 0
many = 0
best = (0, None, None)
stable = None
b_list = list(range(2, 51))
share = []
for b in b_list:
    changed_points = 0
    for a in range(b):
        for c in range(b):
            n = N(a, b, c)
            all_n.append(n)
            if n == 0:
                zero += 1
            if n >= 2:
                many += 1
            k, p2 = kappa(a, b, c)
            if k > 0:
                changed_points += 1
            if k > best[0]:
                best = (k, (a, b, c), p2)
            if k == 0 and b >= 3 and stable is None:
                stable = (a, b, c)
    share.append(changed_points / (b * b))

print("Всего точек:", len(all_n))
print("N = 0:", zero)
print("N >= 2:", many)
print("Максимальная kappa:", round(best[0], 2), "в точке", best[1], "возмущение", best[2])
print("Устойчивая точка:", stable, "N =", N(*stable))
for a2, b2, c2, name in neighbours(*stable):
    print("   ", name, (a2, b2, c2), "N =", N(a2, b2, c2))

plt.figure()
plt.hist(all_n, bins=range(0, max(all_n) + 2), log=True)
plt.xlabel("N(a, b, c)")
plt.ylabel("количество точек")
plt.title("Распределение N при b <= 50")
plt.savefig("hist_N.png")

plt.figure()
plt.plot(b_list, share, "o-")
plt.xlabel("b")
plt.ylabel("доля точек с dN != 0")
plt.title("Доля точек, где хотя бы одно возмущение меняет N")
plt.grid(True)
plt.savefig("share_dN.png")

def pestat(tauler, f, c):
    return tauler[:f]

n = int(input())
for _ in range(n):
    f, c = map(int, input().split())
    tauler = [list(input().strip()) for _ in range(f)]
    for _ in range(f):
        a = input().split()
        tauler.append(a)
    resultat = pestat(tauler, f, c)
    for e in resultat:
        print("".join(e))
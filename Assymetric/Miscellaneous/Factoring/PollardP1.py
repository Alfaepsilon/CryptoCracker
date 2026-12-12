from .. import cc_powmod
from .. import cc_gcd


def PollardP1(N):
    for a in (2, 50):
        for j in range(2, 50):
            a = cc_powmod(N, a, j)
            d = cc_gcd(N, a - 1)
            if d > 1 and d < N:
                print(j)
                return d
            if d == N:
                break

N = 25278635625508666493308246552201172713696885087074386274328225291110718308615266749068051346732186045861503057837421
p = PollardP1(N)
print(p)
q = N // p
print(p, q)
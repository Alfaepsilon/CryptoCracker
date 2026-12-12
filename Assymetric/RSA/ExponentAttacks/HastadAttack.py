import argparse
import gmpy2
from CryptoCracker.Helpers import chinese


def Hastad():
    parser = argparse.ArgumentParser()
    parser.add_argument("--moduli", type=int, action='append', help="List of moduli")
    parser.add_argument("--ciphers", type=int, action='append', help="List of cipher texts")
    parser.add_argument("--public", type=int, help="Public exponent")
    args = parser.parse_args()
    N = args.moduli
    C = args.ciphers
    e = args.public
    x = chinese(C, N)
    m, exact = gmpy2.iroot(x, e)
    print(m)

Hastad()
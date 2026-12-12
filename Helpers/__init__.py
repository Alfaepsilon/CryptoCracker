from .cc_gcd import cc_gcd
from .cc_powmod import cc_powmod
from .chinese import chinese


def ceil_div(a, b):
    return -(-a // b)


__all__ = ["cc_gcd", "cc_powmod", "chinese", "ceil_div"]

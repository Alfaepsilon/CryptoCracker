from .PaddingOracle import decrypt_and_check
from CryptoCracker.Helpers import ceil_div


def _debug_log(enabled, message, *args):
    if enabled:
        if args:
            print(f"{message % args}")
        else:
            print(f"{message}")


def remove_pkcs1_v15_padding(padded_plaintext):
    if padded_plaintext[0:2] != b'\x00\x02':
        raise ValueError("Invalid PKCS#1 v1.5 prefix")
    return padded_plaintext[2:]

def merge_intervals(intervals):
    """Merge overlapping or adjacent intervals."""
    if not intervals:
        return []

    intervals = sorted(intervals)
    merged = [intervals[0]]

    for lower, upper in intervals[1:]:
        previous_lower, previous_upper = merged[-1]

        if lower <= previous_upper + 1:
            merged[-1] = (
                previous_lower,
                max(previous_upper, upper),
            )
        else:
            merged.append((lower, upper))

    return merged


def bleichenbacher(rsa, ciphertext, debug=False):
    k = (rsa.N.bit_length() + 7) // 8
    if k < 3:
        raise ValueError("RSA modulus must be at least 3 bytes for this demo")

    if not decrypt_and_check(ciphertext, rsa):
        raise ValueError("Ciphertext must decrypt to a block starting with 00 02")

    B = pow(2, 8 * (k - 2))

    M = [(2 * B, 3 * B - 1)]
    s = ceil_div(rsa.N, 3 * B)  # Since if s <= N / 3B, r = 0 -> m never reduces.

    _debug_log(debug, "Starting Bleichenbacher attack: k=%d, B=%d, initial s=%d, initial M=%s", k, B, s, M)

    iteration = 0
    while True:
        iteration += 1
        _debug_log(debug, "\nIteration %d: current s=%d, intervals=%s", iteration, s, M)

        if not M:
            raise RuntimeError("No intervals remain")

        if len(M) == 1 and M[0][0] == M[0][1]:
            _debug_log(debug, "Converged to a single interval: %s", M[0])
            plaintext = remove_pkcs1_v15_padding(M[0][0].to_bytes(k, 'big'))
            return int.from_bytes(plaintext, 'big')

        if len(M) == 1 and iteration > 1:
            a, b = M[0]
            r = ceil_div(2 * (b * s - 2 * B), rsa.N)
            search_start = ceil_div(2 * B + r * rsa.N, b)
            search_end = ((3 * B - 1 + r * rsa.N) // a) + 1
            found = False
            while not found:
                for candidate_s in range(search_start, search_end):
                    if decrypt_and_check((ciphertext * pow(candidate_s, rsa.e, rsa.N) % rsa.N), rsa):
                        found = True
                        s = candidate_s
                        _debug_log(debug, "Accepted candidate_s=%d for r=%d", s, r)
                        break
                if not found:
                    r += 1
                    search_start = ceil_div(2 * B + r * rsa.N, b)
                    search_end = ((3 * B - 1 + r * rsa.N) // a) + 1

        else:
            while not decrypt_and_check((ciphertext * pow(s, rsa.e, rsa.N) % rsa.N), rsa):
                s += 1

        new_intervals = []

        for a, b in M:
            r_min = ceil_div(a * s - 3 * B + 1, rsa.N)
            r_max = (b * s - 2 * B) // rsa.N

            for r in range(r_min, r_max + 1):
                lower = max(a, ceil_div(2 * B + r * rsa.N, s))
                upper = min(b, (3 * B - 1 + r * rsa.N) // s)
                if lower <= upper:
                    new_intervals.append((lower, upper))

        M = merge_intervals(new_intervals)
        s += 1
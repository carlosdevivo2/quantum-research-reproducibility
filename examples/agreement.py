"""Four independent bits in the classical example of Agreement and Memory, §1.1.

x is the source history. The independent, uniform strings a and b supply
one reference per laboratory at each date. The carriers are x XOR a and
x XOR b. Exchange the two references at h of the four dates. Symmetry lets
us choose the lowest h bits. This checks the stated decoding rule only.
"""
from itertools import product
from fractions import Fraction


def outcomes(h, k=4):
    mask = (1 << h) - 1
    agree = recovered = 0
    for x, a, b in product(range(1 << k), repeat=3):
        ref_a = (a & ~mask) | (b & mask)
        ref_b = (b & ~mask) | (a & mask)
        report_a = (x ^ a) ^ ref_a
        report_b = (x ^ b) ^ ref_b
        agree += report_a == report_b
        recovered += report_a == report_b == x
    total = 1 << (3 * k)
    return Fraction(agree, total), Fraction(recovered, total)


if __name__ == "__main__":
    print("Crossed pairs | Agreement | Both recover the full history")
    for h in range(5):
        agreement, success = outcomes(h)
        if agreement != 1 or success != Fraction(1, 2**h):
            raise ValueError(f"Unexpected result for h={h}")
        print(f"{h:13} | {float(agreement):9.0%} | {float(success):.2%}")

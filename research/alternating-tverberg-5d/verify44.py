"""Exact integer check for the 44-point moment-curve certificate (Python 3).

Each row lists coefficients in increasing degree. Each character of a block
selects one polynomial, using the one-based mathematical labels.
"""
DENOMINATOR = 750
POLYNOMIALS = (
    (-44, 1638, 3426, -880, -2594, 988),
    (-425, 26549, -368880, -1111844, -387974, 538971),
    (197501, 1462286, -202972380, -111460794, 268435456, -81082059),
    (9883, -332249, -738860, 154890, 581144, -216392),
    (-197525, -1464760, 203040214, 112374819, -267618889, 80414273),
    (-9390, 306536, 1036480, 43809, -1007143, 344219),
)
BLOCKS = (
    (-489, "1234"), (-483, "56123"), (-481, "45612"), (-21, "345"),
    (21, "61234"), (26, "56123"), (1452, "4561"), (1463, "2345"),
    (1498, "6123"), (1511, "45612"),
)


def check(polys, blocks):
    if len(polys) != 6 or any(len(row) != 6 for row in polys):
        raise ValueError("expected six rows with six coefficients each")
    if any(sum(column) for column in zip(*polys)):
        raise ValueError("the polynomial sum is not zero")
    if any(left[0] >= right[0] for left, right in zip(blocks, blocks[1:])):
        raise ValueError("centres must be strictly increasing")
    if "".join(word for _, word in blocks) != "123456" * 7 + "12":
        raise ValueError("the prescribed alternating sequence is incorrect")
    if blocks[1][1] != "56123":
        raise ValueError("missing the insertion site for deletions of colour 4")
    minima = []
    for a, word in blocks:
        values = [sum(c * a**i * DENOMINATOR**(5-i)
                      for i, c in enumerate(polys[int(label)-1])) for label in word]
        if min(values) <= 0:
            raise ValueError(f"nonpositive separation at numerator {a}")
        minima.append(min(values))
    return minima


if __name__ == "__main__":
    for invalid in (POLYNOMIALS[1:] + POLYNOMIALS[:1],
                    tuple(row[::-1] for row in POLYNOMIALS)):
        try:
            check(invalid, BLOCKS)
        except ValueError:
            continue
        raise RuntimeError("negative control was accepted")
    print("44 positions, 6 zero column sums; scaled minima:", *check(POLYNOMIALS, BLOCKS))

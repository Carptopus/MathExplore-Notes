"""Two wrap-around endings omitted from the three-step application."""
from reverse_certificate import (HEAD, STEP, END, Q, advance, initial, tail,
                                 dot, filter_axes, strip, digits, propose,
                                 positive, check, formula, direct, guard)

TWO = ((15, 12, (0, 1, 3, 4)), END[1])
THREE = ((13, 12, (0, 1, 3, 4)),) + END


def verify(r, ops):
    # Last r vertices start at d=N-r and the extra edge goes to 3-r.
    e = tail(ops)
    v = initial(HEAD)
    table = {}
    for d in range(4, 36):
        guard()
        if d+r >= 8:
            # Reindex the sole varying distance as the column index.
            table[1, d] = dot(v, e)
        v = advance(v)
    check(table[1, 8-r], direct(r))
    w = strip(filter_axes(table), 1)
    for d in range(8-r, 24):
        check(w[d], digits(w[d]))
    for b in (24, 25):
        params = propose(w[b::2], r+b)
        positive(params)
        for s in range(6):
            check(w[b+2*s], formula(params, s))
    try:
        check(table[1, 8-r] + Q**6, direct(r))
    except AssertionError as exc:
        assert str(exc) == "identity"
    else:
        raise AssertionError("altered coefficient accepted")
    print("gap", r, "corner terms", 24-(8-r), "two 6-term strips; mutation rejected", guard())


if __name__ == "__main__":
    verify(2, TWO)
    verify(3, THREE)

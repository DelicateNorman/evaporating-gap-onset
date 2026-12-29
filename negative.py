"""Bad bracket, endpoint and Taylor radius tests."""

from verify import classify, verify, step, one

a = 27412280436
cases = [
    (verify, (a, a + 3), "interval"),
    (verify, (a + 1, a), "interval"),
    (verify, (float(a), a + 1), "interval"),
    (classify, (0,), "range"),
    (classify, (10**11,), "range"),
    (step, (0, 2 * one, one, 1, one / 1000), "domain"),
    (step, (0, one / 4, one / 4, 1, one / 900), "domain"),
    (verify, (a + 2, a + 3), "wrong endpoint"),
    (verify, (a - 1, a), "wrong endpoint"),
]
for i, (f, args, err) in enumerate(cases):
    try:
        f(*args)
    except ValueError as e:
        if str(e) != err:
            raise
        print(i, err, "rejected")
        continue
    raise ArithmeticError("accepted wrong input")

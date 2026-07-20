import secrets


def share_value(x: int, p: int):
    """
    3-party additive secret sharing:

    x = s1 + s2 + s3 (mod p)

    Each share individually reveals no information about x.
    """

    if not isinstance(x, int):
        raise ValueError("x must be int")
    if not (0 <= x < p):
        raise ValueError("x must be in [0, p-1]")

    s1 = secrets.randbelow(p)
    s2 = secrets.randbelow(p)
    s3 = (x - s1 - s2) % p

    return s1, s2, s3


def reconstruct(shares, p: int) -> int:
    """
    Reconstruct value from additive shares.
    """
    return sum(shares) % p


# Optional alias (explicitly mentioned in assignment)
def share_bid(bid: int, p: int):
    return share_value(bid, p)

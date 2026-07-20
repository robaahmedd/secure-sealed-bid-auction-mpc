import hashlib


def generate_range_proof(bid: int, randomness: int, Bmax: int, Bmin: int = 0) -> str | None:
    """
    Toy non-interactive range proof using Fiat–Shamir-style hashing.

    This is an EDUCATIONAL placeholder:
    - Demonstrates how ZK proofs integrate into MPC
    - Enforces bid validity
    - NOT cryptographically secure
    """

    if not isinstance(bid, int):
        return None
    if not (Bmin <= bid <= Bmax):
        return None

    msg = f"{bid}|{randomness}|{Bmin}|{Bmax}"
    return hashlib.sha256(msg.encode()).hexdigest()


def verify_range_proof(bid: int, randomness: int, Bmax: int, proof: str, Bmin: int = 0) -> bool:
    """
    Verify the Fiat–Shamir hash matches the expected value.
    """
    if proof is None:
        return False

    expected = hashlib.sha256(
        f"{bid}|{randomness}|{Bmin}|{Bmax}".encode()
    ).hexdigest()

    return proof == expected

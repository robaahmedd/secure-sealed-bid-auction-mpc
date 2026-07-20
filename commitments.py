import secrets
from dataclasses import dataclass

# Shared prime modulus
P = 2**127 - 1

# Toy EC-like generators over Z_p
# (Educational simplification of Pedersen commitments)
G = secrets.randbelow(P - 2) + 2
H = secrets.randbelow(P - 2) + 2


@dataclass(frozen=True)
class Commitment:
    """
    Pedersen commitment container.
    IMPORTANT: Does NOT store bid or randomness.
    """
    C: int


def generate_commitment_params():
    """Expose public commitment parameters (G, H, p)."""
    return G, H, P


def commit_bid(bid: int, randomness: int) -> Commitment:
    """
    Pedersen commitment:
    C = bG + rH (mod p)
    """
    C = (bid * G + randomness * H) % P
    return Commitment(C=C)


def verify_commitment(commitment: Commitment) -> bool:
    """
    Commitment validity check.
    In this educational setting, this verifies domain correctness.
    """
    return isinstance(commitment.C, int) and 0 <= commitment.C < P


def open_commitment(commitment: Commitment, bid: int, randomness: int) -> bool:
    """
    Verify that a commitment opens correctly
    to (bid, randomness).
    """
    C_check = (bid * G + randomness * H) % P
    return C_check == commitment.C

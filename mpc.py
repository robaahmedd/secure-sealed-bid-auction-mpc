# Shared large prime modulus for MPC arithmetic
P = 2**127 - 1


# Basic arithmetic operations modulo p
# (These simulate local MPC operations)
def mpc_add(a, b, p): 
    return (a + b) % p

def mpc_sub(a, b, p): 
    return (a - b) % p

def mpc_mult(a, b, p): 
    # Educational placeholder (not a real MPC multiplication)
    return (a * b) % p


def receive_shares(storage: dict, bidder_id: int, share_value: int):
    """
    Store one additive share on a server.
    (Included for conceptual completeness)
    """
    storage[bidder_id] = share_value


def compute_difference(a_share: int, b_share: int, p: int) -> int:
    """
    Local difference computation performed by each server:
    δ_i = x_i − y_i (mod p)
    """
    return (a_share - b_share) % p


def reconstruct_difference(diff_shares, p: int) -> int:
    """
    Reconstruct total difference:
    δ = Σ δ_i (mod p)
    """
    return sum(diff_shares) % p


def compare(a_shares, b_shares, p: int) -> int:
    """
    MPC comparison protocol:

    1) Each server computes local differences
    2) Differences are exchanged
    3) The total difference is reconstructed
    4) Sign is interpreted modulo p

    Returns:
      1  if a ≥ b
     -1  if a < b
    """

    # Simulating 3 servers (S1, S2, S3)
    deltas = [
        compute_difference(a_shares[i], b_shares[i], p)
        for i in range(3)
    ]

    diff = reconstruct_difference(deltas, p)

    if diff == 0:
        return 1

    # Interpret mod-p value as signed integer
    # [0, p/2) → positive
    # [p/2, p) → negative
    return 1 if diff < p // 2 else -1


def mpc_compare(a_shares, b_shares, p: int) -> int:
    """Alias for clarity in MPC context."""
    return compare(a_shares, b_shares, p)


def find_max_bid(bidders, shares, p: int):
    """
    Iteratively compute the maximum bid using MPC comparisons.

    Returns:
      (winner_id, winning_bid)
    """

    if not bidders:
        raise ValueError("No bidders")

    winner = bidders[0]
    winner_shares = shares[winner]

    for bidder in bidders[1:]:
        if compare(winner_shares, shares[bidder], p) == -1:
            winner = bidder
            winner_shares = shares[bidder]

    # Reconstruct only the winning bid
    winning_bid = sum(winner_shares) % p
    return winner, winning_bid


def mpc_argmax(bidders, shares, p: int):
    """Alias required by some assignment specs."""
    return find_max_bid(bidders, shares, p)

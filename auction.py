import secrets
from commitments import commit_bid, verify_commitment, open_commitment
from zk_proofs import generate_range_proof, verify_range_proof
from secret_sharing import share_value
from mpc import P, find_max_bid


class AuctionSystem:
    """
    Secure Sealed-Bid Auction using 3-party arithmetic MPC.

    Responsibilities:
    - Accept bids privately
    - Enforce bid validity using commitments + ZK proofs
    - Secret-share bids across 3 simulated servers
    - Compute the maximum bid using MPC comparison
    """

    def __init__(self, Bmax: int, Bmin: int = 0):
        self.Bmax = Bmax
        self.Bmin = Bmin

        # IMPORTANT PRIVACY GUARANTEE:
        # No plaintext bids are stored or processed by the servers.
        self.shares = {}         # bidder_id -> (s1, s2, s3)
        self.commitments = {}    # bidder_id -> Pedersen commitment
        self._openings = {}      # bidder_id -> (bid, randomness), client-side only

    def register_bidder(self, bidder_id: int, bid: int):
        """
        Register a bidder by:
        1) Committing to the bid
        2) Proving the bid is within the allowed range
        3) Secret-sharing the bid among 3 servers
        """

        # Randomness used for Pedersen commitment
        r = secrets.randbelow(P)

        # 1) Pedersen commitment: C = bG + rH (mod p)
        C = commit_bid(bid, r)
        if not verify_commitment(C):
            raise Exception("Commitment verification failed.")

        # 2) Zero-Knowledge range proof (educational / toy implementation)
        # Ensures bid ∈ [Bmin, Bmax] before it enters the MPC protocol
        proof = generate_range_proof(bid, r, self.Bmax, self.Bmin)
        if proof is None or not verify_range_proof(bid, r, self.Bmax, proof, self.Bmin):
            raise Exception(f"Invalid bid: must be in [{self.Bmin}, {self.Bmax}].")

        # 3) 3-party additive secret sharing of the bid
        # Each share is sent to a different (simulated) server
        s1, s2, s3 = share_value(bid % P, P)

        # Store data without revealing the bid
        self.shares[bidder_id] = (s1, s2, s3)
        self.commitments[bidder_id] = C

        # Commitment opening stored privately (used only for winner verification)
        self._openings[bidder_id] = (bid, r)

    def run_auction(self):
        """
        Run the MPC auction protocol and return:
        (winner_id, winning_bid)

        Only the winner and winning amount are revealed.
        """

        if not self.shares:
            raise Exception("No valid bidders.")

        bidder_ids = list(self.shares.keys())

        # MPC-based maximum computation (no plaintext bids revealed)
        winner_id, winning_bid = find_max_bid(bidder_ids, self.shares, P)

        # Final integrity check:
        # Verify that the winning bid matches its commitment
        bid, r = self._openings[winner_id]

        if bid != winning_bid:
            raise Exception("Internal mismatch: MPC result != commitment opening.")

        if not open_commitment(self.commitments[winner_id], winning_bid, r):
            raise Exception("Commitment opening failed for winner.")

        return winner_id, winning_bid

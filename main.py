from auction import AuctionSystem


def run_case(bids, Bmin=100, Bmax=1000):
    """
    Run a test auction instance.
    Invalid bids are rejected before MPC.
    """
    auction = AuctionSystem(Bmax=Bmax, Bmin=Bmin)

    for i, b in enumerate(bids, start=1):
        try:
            auction.register_bidder(i, b)
        except Exception as e:
            print(f"Bidder {i} rejected: {e}")

    winner, amount = auction.run_auction()
    print(f"Winner = {winner}, Winning Bid = {amount}\n")


print("Example 1:")
run_case([150, 920, 600])

print("Example 2:")
run_case([350, 350, 100, 300])

print("Example 3:")
run_case([10, 999, 300, 700, 2000])  # Invalid bids rejected

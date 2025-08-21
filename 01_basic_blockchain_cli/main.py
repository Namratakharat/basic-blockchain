from blockchain import Blockchain

def demo():
    bc = Blockchain(difficulty=4)
    # Add some demo transactions
    bc.add_transaction("alice", "bob", 2.5, {"note": "coffee"})
    bc.add_transaction("satoshi", "alice", 10, {"note": "thanks"})
    mined = bc.mine(reward_address="miner-001")
    if mined:
        print("Mined Block:", mined)
    else:
        print("Nothing to mine.")

    # More txns
    bc.add_transaction("bob", "charlie", 1.0)
    bc.add_transaction("dora", "alice", 0.42, {"note": "tip"})
    bc.mine(reward_address="miner-001")

    print("\n=== BLOCKCHAIN ===")
    for block in bc.chain:
        print(vars(block))

    print("\nChain valid?", bc.is_chain_valid())

if __name__ == "__main__":
    demo()

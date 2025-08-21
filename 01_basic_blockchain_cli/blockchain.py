from __future__ import annotations
import time
from typing import List, Dict, Any, Optional
from block import Block

class Blockchain:
    def __init__(self, difficulty: int = 4):
        self.unconfirmed_transactions: List[Dict[str, Any]] = []
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.create_genesis_block()

    def create_genesis_block(self) -> None:
        genesis_block = Block(index=0, timestamp=time.time(), transactions=[], previous_hash="0")
        # Mine genesis according to difficulty for consistency (optional)
        self.proof_of_work(genesis_block)
        self.chain.append(genesis_block)

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, recipient: str, amount: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        tx = {"sender": sender, "recipient": recipient, "amount": amount, "metadata": metadata or {}}
        self.unconfirmed_transactions.append(tx)

    def proof_of_work(self, block: Block) -> str:
        prefix = "0" * self.difficulty
        while True:
            hash_val = block.compute_hash()
            if hash_val.startswith(prefix):
                return hash_val
            block.nonce += 1

    def add_block(self, block: Block, proof: str) -> bool:
        if block.previous_hash != self.last_block.compute_hash():
            return False
        if not proof.startswith("0" * self.difficulty) or proof != block.compute_hash():
            return False
        self.chain.append(block)
        return True

    def mine(self, reward_address: str = "network") -> Optional[Block]:
        if not self.unconfirmed_transactions:
            return None
        # include mining reward
        self.unconfirmed_transactions.append({"sender": "network", "recipient": reward_address, "amount": 1.0, "metadata": {"type": "mining_reward"}})
        new_block = Block(index=len(self.chain), timestamp=time.time(), transactions=self.unconfirmed_transactions.copy(), previous_hash=self.last_block.compute_hash())
        proof = self.proof_of_work(new_block)
        added = self.add_block(new_block, proof)
        if added:
            self.unconfirmed_transactions.clear()
            return new_block
        return None

    def is_chain_valid(self) -> bool:
        if not self.chain:
            return True
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i-1]
            if curr.previous_hash != prev.compute_hash():
                return False
            if not curr.compute_hash().startswith("0" * self.difficulty):
                return False
        return True

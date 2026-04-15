
import hashlib
import time

class Block:
    def __init__(self, index, previous_hash, miner, transactions=None):
        self.index = index
        self.timestamp = time.time()
        self.previous_hash = previous_hash
        self.miner = miner
        self.transactions = transactions or []
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = (
            str(self.index)
            + str(self.timestamp)
            + str(self.previous_hash)
            + str(self.miner)
            + str(self.transactions)
            + str(self.nonce)
        )
        return hashlib.sha256(data.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
        return self.hash

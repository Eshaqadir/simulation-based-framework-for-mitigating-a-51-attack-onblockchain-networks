
from block import Block

class Blockchain:

    def __init__(self, difficulty=2):
        self.chain = [self.create_genesis_block()]
        self.difficulty = difficulty

    def create_genesis_block(self):
        return Block(0, "0", "GENESIS")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, miner):
        last = self.get_last_block()
        block = Block(last.index + 1, last.hash, miner)
        block.mine_block(self.difficulty)
        self.chain.append(block)
        return block

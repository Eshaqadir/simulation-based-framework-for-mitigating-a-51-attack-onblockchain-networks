
import random
from blockchain import Blockchain
from miner import Miner
from mitigation import lpc_defense

class Simulation:

    def __init__(self, nodes=10, attacker_power=0.6, steps=100, mitigation=False):
        self.nodes = nodes
        self.steps = steps
        self.mitigation = mitigation
        self.blockchain = Blockchain()

        honest_power = (1 - attacker_power) / (nodes - 1)
        self.miners = []

        for i in range(nodes - 1):
            self.miners.append(Miner(f"Miner{i}", honest_power))

        self.attacker = Miner("Attacker", attacker_power, True)
        self.miners.append(self.attacker)

    def run(self):

        for _ in range(self.steps):

            miner = random.choice(self.miners)

            if miner.attempt_mine():
                self.blockchain.add_block(miner.name)

                if self.mitigation:
                    if not lpc_defense(self.blockchain.chain):
                        self.blockchain.chain.pop()

        return self.blockchain

    def attack_rate(self):
        total = len(self.blockchain.chain)
        attacker_blocks = len([b for b in self.blockchain.chain if b.miner == "Attacker"])
        return attacker_blocks / total if total else 0

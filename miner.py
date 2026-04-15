
import random

class Miner:

    def __init__(self, name, power, malicious=False):
        self.name = name
        self.power = power
        self.malicious = malicious

    def attempt_mine(self):
        return random.random() < self.power


class AttackModule:

    def __init__(self):
        self.private_chain = []

    def start_private_chain(self, block):
        self.private_chain = [block]

    def add_block(self, block):
        self.private_chain.append(block)

    def length(self):
        return len(self.private_chain)

    def release_attack(self, public_chain):
        if len(self.private_chain) > len(public_chain):
            return self.private_chain
        return public_chain

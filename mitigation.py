
def lpc_defense(chain, limit=6):
    if len(chain) < limit:
        return True
    last = chain[-1].miner
    count = 0
    for b in reversed(chain):
        if b.miner == last:
            count += 1
        else:
            break
    if count >= limit:
        return False
    return True

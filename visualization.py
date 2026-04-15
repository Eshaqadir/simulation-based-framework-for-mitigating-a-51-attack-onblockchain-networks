
import matplotlib.pyplot as plt

def plot_miner_distribution(chain):

    miners = [b.miner for b in chain]
    unique = list(set(miners))
    counts = [miners.count(u) for u in unique]

    plt.bar(unique, counts)
    plt.title("Blocks mined by each miner")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

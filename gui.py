
import tkinter as tk
from simulation import Simulation
from visualization import plot_miner_distribution

class Dashboard:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Blockchain 51% Attack Simulator")

        tk.Label(self.root, text="Number of Nodes").pack()
        self.nodes = tk.Entry(self.root)
        self.nodes.insert(0, "10")
        self.nodes.pack()

        tk.Label(self.root, text="Attacker Hash Power (0-1)").pack()
        self.power = tk.Entry(self.root)
        self.power.insert(0, "0.6")
        self.power.pack()

        self.mitigation = tk.IntVar()

        tk.Checkbutton(
            self.root,
            text="Enable LPC Defense",
            variable=self.mitigation
        ).pack()

        tk.Button(self.root, text="Run Simulation", command=self.run).pack()

        self.output = tk.Text(self.root, height=10)
        self.output.pack()

        self.root.mainloop()

    def run(self):

        nodes = int(self.nodes.get())
        power = float(self.power.get())
        mit = bool(self.mitigation.get())

        sim = Simulation(nodes=nodes, attacker_power=power, mitigation=mit)
        chain = sim.run()

        rate = sim.attack_rate()

        self.output.insert(tk.END, f"Blockchain size: {len(chain.chain)}\n")
        self.output.insert(tk.END, f"Attack success rate: {rate:.2f}\n")

        plot_miner_distribution(chain.chain)

if __name__ == "__main__":
    Dashboard()

"""Opposite-direction transfers acquire account locks in a consistent order."""
from threading import Lock
from concurrent.futures import ThreadPoolExecutor


class Ledger:
    def __init__(self):
        self.balances = [10000, 10000]
        self.locks = [Lock(), Lock()]

    def transfer(self, source, target, amount):
        if {source, target} != {0, 1} or type(amount) is not int or amount <= 0:
            raise ValueError("Use distinct accounts and positive integer cents")
        first, second = sorted((source, target))
        with self.locks[first], self.locks[second]:
            if self.balances[source] < amount:
                return False
            self.balances[source] -= amount
            self.balances[target] += amount
            return True


def stress():
    ledger = Ledger()
    def run(src):
        return sum(ledger.transfer(src, 1-src, 1) for _ in range(2000))
    with ThreadPoolExecutor(4) as pool:
        counts = list(pool.map(run, [0, 1, 1, 0]))
    return sum(counts), ledger.balances


if __name__ == "__main__":
    print("Transfers and ending balances:", stress())

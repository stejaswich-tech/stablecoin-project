class StableCoin:
    def __init__(self):
        self.balances = {}
        self.total_supply = 0

    def mint(self, wallet, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")
        self.balances[wallet] = self.balances.get(wallet, 0) + amount
        self.total_supply += amount
        return True

    def burn(self, wallet, amount):
        if wallet not in self.balances or self.balances[wallet] < amount:
            raise ValueError("Insufficient balance")
        self.balances[wallet] -= amount
        self.total_supply -= amount
        return True

    def transfer(self, from_wallet, to_wallet, amount):
        if self.balances.get(from_wallet, 0) < amount:
            raise ValueError("Insufficient balance")
        self.balances[from_wallet] -= amount
        self.balances[to_wallet] = self.balances.get(to_wallet, 0) + amount
        return True

    def get_balance(self, wallet):
        return self.balances.get(wallet, 0)

    def get_total_supply(self):
        return self.total_supply


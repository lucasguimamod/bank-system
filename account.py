class Account:
    def __init__(self, number, owner, balance):
        self.number = number
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter()
    def balance(self, new_balance):
        if new_balance < 0:
            raise ValueError('Saldo não pode ser negativo!')

        self._balance = new_balance
class Account:
    def __init__(self, number, owner, balance):
        self.number = number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
        else:
            raise ValueError('Valor igual ou inferior a zero! Tente novamente!')

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance = self.balance - amount
            else:
                raise ValueError('Saldo insuficiente!')
        else:
            raise ValueError('Valor igual ou inferior a zero! Tente novamente!')

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, new_balance):
        if new_balance < 0:
            raise ValueError('Saldo não pode ser negativo!')

        self._balance = new_balance
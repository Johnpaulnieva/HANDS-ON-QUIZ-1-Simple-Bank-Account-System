from django.db import models


class Account(models.Model):
    name = models.CharField(max_length=100)
    _balance = models.FloatField(default=0)

    # Instance Method
    def display_info(self):
        return f"Account of {self.name} has balance {self._balance}"

    # Behavior Methods
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
            return True
        return False

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.save()
            return True
        return False

    # Getter
    def get_balance(self):
        return self._balance

    # Setter
    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
            return True
        return False
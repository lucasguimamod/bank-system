from account import *

def main():
    user = int(input('Digite a opção desejada:\n'
    '1 - Ver saldo\n'
    '2 - Depositar\n'
    '3 - Sacar\n'
    'Escolha: '))
    if user == 2:
        while True:
            try:
                amount = float(input('Valor do depósito: '))
                break
            except ValueError:
                print('Tipo de entrada de dados inválida! Tente novamente!')
                continue
        account1.deposit(amount)
        print('Depósito realizado com sucesso!')
    elif user == 2:
        while True:
            try:
                amount = float(input('Valor do saque: '))
                break
            except ValueError:
                print('Tipo de entrada de dados inválida! Tente novamente!')
                continue
        account1.withdraw(amount)
        print('Saque realizado com sucesso!')

if __name__ == __main__:
    main()
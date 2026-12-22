from account import *

account1 = Account(1, 'Lucas', 1000)

def main():
    while True:
        while True:
            try:
                user = int(input('Digite a opção desejada:\n'
                '1 - Ver saldo\n'
                '2 - Depositar\n'
                '3 - Sacar\n'
                '4 - Sair\n'
                'Escolha do usuário: '))
                break
            except ValueError:
                print('Entrada inválida! Digite um número!')
                continue
        
        if user == 1:
            print(f'Seu saldo atual é {account1.balance:.2f}')
            continue
        elif user == 2:
            while True:
                try:
                    amount = float(input('Valor do depósito: '))
                    account1.deposit(amount)
                    print('Depósito realizado com sucesso!')
                    break
                except ValueError as error:
                    print(error)
                    continue
            
        elif user == 3:
            while True:
                try:
                    amount = float(input('Valor do saque: '))
                    account1.withdraw(amount)
                    print('Saque realizado com sucesso!')
                    break
                except ValueError as error:
                    print(error)
                    continue
        elif user == 4:
            print('Obrigado por utilizar nosso banco!')
            break
        else:
            print('Opção inválida! Tente novamente!')
            continue

if __name__ == '__main__':
    main()
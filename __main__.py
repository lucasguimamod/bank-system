from account import *

account1 = Account(1, 'Lucas', 1000)
account2 = Account(2, 'Maria', 2000)
accounts = [account1, account2]

def main():
    while True:
        while True:
            selected_account = None
            found = False
            for account in accounts:
                print(f'ID: {account.number} | Nome: {account.owner}')
            try:
                user = int(input('Digite o ID da conta: '))
                for account in accounts:
                    if user == account.number:
                        selected_account = account
                        found = True
                        break
                break
            except ValueError:
                print('Entrada inválida! Tente novamente!')
                continue
        if not found:
            print('Conta não encontrada! Tente novamente!')
            continue

        while True:
            try:
                user = int(input('Digite a opção desejada:\n'
                '1 - Ver saldo\n'
                '2 - Depositar\n'
                '3 - Sacar\n'
                '4 - Sair da conta\n'
                '5 - Fechar o programa\n'
                'Escolha do usuário: '))
                break
            except ValueError:
                print('Entrada inválida! Digite um número!')
                continue
        
        if user == 1:
            print(f'Seu saldo atual é {selected_account.balance:.2f}')
            continue
        elif user == 2:
            while True:
                try:
                    amount = float(input('Valor do depósito: '))
                    selected_account.deposit(amount)
                    print('Depósito realizado com sucesso!')
                    break
                except ValueError as error:
                    print(error)
                    continue
            
        elif user == 3:
            while True:
                try:
                    amount = float(input('Valor do saque: '))
                    selected_account.withdraw(amount)
                    print('Saque realizado com sucesso!')
                    break
                except ValueError as error:
                    print(error)
                    continue
        elif user == 4:
            break
        
        elif user == 5:
            print('Obrigado por utilizar nosso banco!')
            break
        else:
            print('Opção inválida! Tente novamente!')
            continue

if __name__ == '__main__':
    main()
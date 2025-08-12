menu = """
   [1] Depositar
   [2] Sacar
   [3] Extrato
   [0] Sair

"""
saldo = 0
extrato = ""
limite = 500
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print("Depósito realizado com sucesso.")
        else:
            print("Erro! Informe um valor válido!")

    elif opcao == "2":
        valor = float(input("Informe o valor do saque: "))

        if valor > saldo:
            print("Erro! Saldo insuficiente.")

        elif valor > limite:
            print("Erro! O valor do saque excede o limite.")

        elif numero_saques >= LIMITE_SAQUES:
            print("Erro! Limite de saques diários atingido.")

        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1
            print("Saque realizado com sucesso.")

        else:
            print("Erro! Informe um valor válido.")

    elif opcao == "3":
        print("=== Extrato ===")
        print(extrato)
        print(f"Saldo: R$ {saldo:.2f}")
        print("===============")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")
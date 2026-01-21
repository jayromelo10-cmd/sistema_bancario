#saque =float(input("Digite a opção desejada: "))
Menu ="""
====== Menu =====
      
[1] Depósito
[2] sacar
[3] Extrato
[4] Sair

==========> """

saldo = 0
limite_diario = 500
extrato = " "
numero_saques = 0
limite_saque = 3

while True:
    opcao = input(Menu)
   
    if opcao == "1":
        valor = float(input("Informe o valor do depósito: R$"))
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R${valor:.2f}\n"

        else:
            print("Operação falou! o valor informado é invalido.")

    elif opcao == "2":
        valor = float(input("Digite o valor do saque: R$"))
        excedeu_saque = valor > limite_diario
        excedeu_limite = valor > saldo
        qtd_saque = numero_saques >= limite_saque

        if excedeu_limite:
            print("Sua operação falhou, o valor de saque excede o limite!")
        elif excedeu_saque:
            print("Sua operação falou, saldo insuficiênte!")
        elif qtd_saque:
            print("Quantidade max permitida de saques, tente novamente amanha.")

        elif valor > 0:
            saldo -= valor
            extrato += f"saque: R$ {valor:.2f}\n"
            numero_saques += 1

        else:
            print("Operação falhou! o valor informada é invalido.")

    elif opcao == "3":
        print("\n========= EXTRATO ============")
        print("Não foram realizado nenhuma movimentação. " if not extrato else extrato)
        print(f"\nSaldo: R${saldo:.2f}")
        print("==============================")

    elif opcao == "4":
        break

    else:
        print("Operação invalida, por favor selecione a operaçao desejada.")

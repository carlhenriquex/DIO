def inicio():
    try:
        opcao = int(input(f'''
            _________________________________________                     
            BANCO DIO   
            Bem-vindo!
            
            Selecione a opção que deseja realizar:
            [1] login
            [2] criar usuario
            [3] criar conta
            [4] listar contas
            [0] sair
            '''
            ))
        return opcao
    
    except ValueError:
        print("Digite uma opção válida")

def menu(clientes, saldo, usuario):
    operacao = int(input(f'''
        _________________________________________                     
        BANCO DIO   
        Olá, {clientes[usuario]['nome']}!
        Saldo: {saldo}
        
        Selecione a operação que deseja realizar:
        [1] Saque
        [2] Depósito
        [3] Extrato
        [0] Sair
        '''
        ))
    return operacao

def login(clientes, contas, saques, limite_diario, depositos):        
    try:
        
        usuario = int(input("Informe seu cpf sem pontos ou traço: "))
        conta = int(input("Informe o número da conta: "))
        
        validar_usuario = (usuario in clientes) and (conta in contas) and (usuario == contas[conta]["cliente"])

                                                                                
        if validar_usuario:

            saldo = contas[conta]["saldo"]
            while True:

                operacao = menu(clientes, saldo, usuario)
                            
                match operacao:
                            
                    case 1:
                        saldo, limite_diario = saque(saldo, saques, limite_diario)
                    
                    case 2:
                        saldo = deposito(saldo, depositos)
                    
                    case 3:
                        extrato(depositos, saques, saldo)
                        
                    case 0:
                        print("SESSÃO ENCERRADA.")
                        break

                    case _:
                        print("Operação invalida!")
                                    
        else:
            print("Usuário inexistente")
    
    except ValueError:
        print("Número inválido, informe seus dados corretamente contendo apenas números.")


# OPERAÇÕES DO MENU

def saque(saldo, saques, limite_diario):
    if limite_diario > 0:

        valor = float(input("\n[SAQUE] Informe quanto deseja sacar: "))

        if valor > saldo:
            print("Saldo insuficiente.")

        else:
            if (valor < 1) or (valor > 500):
                print("O valor excede o limite permitido por saque. Informe um valor entre R$1 e R$500")
            
            else:
                saldo -= valor
                saques.append(valor)
                limite_diario -= 1
                print(f"Saque realizado! Novo saldo: R$ {saldo:.2f}")
                
    else:
        print("Limite diário de saque atingido")
    
    return saldo, limite_diario


def deposito(saldo, depositos):
    valor = float(input("\n[DEPÓSITO] Informe o valor: "))

    if valor < 1:
        print("Valor inválido!")
    else:
        saldo += valor
        depositos.append(valor)
        print(f"Depósito realizado! Novo saldo: R$ {saldo:.2f}")
        
    return saldo


def extrato(depositos, saques, saldo):
    if depositos or saques:
        print(f"\nEXTRATO TOTAL:")
        print("____________________")
    
        print("\nDEPÓSITOS:")
        for deposito in depositos:
            print(f" + R$ {deposito:.2f}")
    
        print("\nSAQUES:")
        for saque in saques:
            print(f" - R$ {saque:.2f}")
            
        print(f"\nSaldo atual: R$ {saldo:.2f}")
                    
    else:
        print(" Não foram realizadas movimentações.")        
    
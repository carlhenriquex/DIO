from functions import inicio, menu, login, saque, deposito, extrato

if __name__ == "__main__":

    limite_diario = 3
    depositos = []
    saques = []
    AGENCIA = "0001"

    clientes = {
        12345678900:{"nome": "Carlos Henrique", "data_nascimento": "01/01/2000"},
        12345678901:{"nome": "Davi Gabriel", "data_nascimento": "02/01/2000"}
    }
    contas = {
        1:{"agencia":AGENCIA, "cliente": 12345678900, "saldo": 1300},
        2:{"agencia":AGENCIA, "cliente": 12345678901, "saldo": 5400},
    }
    
  
    while True:  

        opcao = inicio()
        
        match opcao:
            
            case 1:
                login(clientes, contas, saques, limite_diario, depositos)
            
            case 2:
                print("criar usuário")
                
            case 3:
                print("criar conta")
                
            case 4:
                print(clientes)
                
            case 0:
                print("sair")
                break
            
            case _:
                print("operação inválida")
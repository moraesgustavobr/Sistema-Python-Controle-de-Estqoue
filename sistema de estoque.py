estoque = {
    "notebook": {"quantidade": 10, "preco": 2500.00},
    "mouse": {"quantidade": 25, "preco": 35.00},
    "teclado": {"quantidade": 30, "preco": 49.90}
}


while True: 
    print("--- MENU INICIAL ---") 
    funcao_escolhida = int(input("[ 1 ] VISUALIZAR ESTOQUE | [ 2 ] ADICIONAR ESTOQUE | [ 3 ] RETIRAR ESTOQUE | [ 0 ] ENCERRAR SISTEMA: ")) #o usuário escolhe o que quer fazer no sistema
    
    if funcao_escolhida == 0: #encerra o sistema
        print("Encerrando o programa, Até logo")
        break
    
    elif funcao_escolhida == 1: #aqui o usuário recebe na tela todos os produtos com seu estoque e preço
        for item, dados in estoque.items():
            print(f"{item}: Quantidade = {dados['quantidade']} | Preço = R${dados['preco']:.2f}")
            
        funcao_escolhida = int(input("[ 1 ] MENU INICIAL | [ 0 ] ENCERRAR SISTEMA: ")) #aqui ele decide entre encerrar o sistema ou voltar para o menu e realizar outras operações
        if funcao_escolhida == 1:
            continue
        
        elif funcao_escolhida == 0:
            break
        
    elif funcao_escolhida == 2:   #aqui o usuario adiciona um novo estoque para produtos cadastrados
        
        while True:
            produto_adicionar_estoque = input("Qual produto deseja adicinoar estoque? ")

            
            if produto_adicionar_estoque not in estoque: #valida se o produto está cadastrado, se não estiver volta para a inserção de um produto cadastrado
                print(f"{produto_adicionar_estoque} não foi encontrado! Escolha um produto cadastrado.")
                continue

            elif produto_adicionar_estoque in estoque: 
                quantidade = int(input("Quantidade para adicionar = "))
                estoque[produto_adicionar_estoque]['quantidade'] += quantidade
                print(f"Quantidade atualizada: {estoque[produto_adicionar_estoque]['quantidade']}")
            
                            
            funcao_escolhida = int(input("[ 1 ] ADICIONAR ESTOQUE | [ 2 ] MENU INICIAL: ")) #aqui ele decide entre voltar para o menu e realizar outras operações ou adicionar mais algum estoque

            if funcao_escolhida == 1:
                continue
                        
            elif funcao_escolhida == 2:
                break
    elif funcao_escolhida == 3: #função para remover estoque dos produtos cadastrados
        
        while True: 
            
            produto_remover_estoque = input("Qual produto deseja remover estoque? ")
            
            if produto_remover_estoque not in estoque: #verifica se o produto está cadastrado
                print(f"{produto_remover_estoque} não foi encontrado! Escolha um produto cadastrado.")
                continue
            
            while True:  #verifica se o valor é inteiro e maior que zero
                try:
                    quantidade_remover = int(input("Quantidade que deseja remover do estoque = "))
                    
                    if quantidade_remover == 0:
                        print("Quantidade Inválida! Insira um valor maior que Zero")
                        continue
                    else:
                        break
                    
                except ValueError:
                    print("Valor inválido! O valor deve ser um valor inteiro, sem casas decimais.")
            
            
                
            if quantidade_remover > estoque[produto_remover_estoque]['quantidade']: #aqui valida se há estoque suficiente para remover.
                print(f"A Quantidade é maior do que o estoque atual. Insira um valor menor ou igual a {estoque[produto_remover_estoque]['quantidade']}")
                continue
                
            else: #remove o estoque, exibe o estoque atualizado
                estoque[produto_remover_estoque]['quantidade'] -= quantidade_remover
                print(f"Quantidade atualizada: {estoque[produto_remover_estoque]['quantidade']}")
                    
                funcao_escolhida = int(input("[ 1 ] REMOVER ESTOQUE | [ 2 ] MENU INICIAL: ")) #aqui ele decide entre voltar para o menu e realizar outras operações ou remover mais algum estoque

                if funcao_escolhida == 1:
                    continue
                        
                elif funcao_escolhida == 2:
                    break
                
            
            
            
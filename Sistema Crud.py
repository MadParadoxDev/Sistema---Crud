print('Bem vindo ao sistema de salvar clientes com as idades !!')
clientes=[]
while True:
    o = input('''Digite uma Opção:
    [1] Cadastrar
    [2] Listar
    [3] Editar
    [4] Excluir
    [5] Sair ''')
# esta linha cadastra 
    if o == '1':
        cliente={}
        nome=str(input('nome do cliente : '))
        idade= int(input('digite a idade'))
        cliente["nome"]=nome
        cliente["idade"]=idade
        clientes.append(cliente)
#esta linha mostra quem esta salvo 
    if o== '2':
        if not clientes:
            print('Lista vazia')
        else:
            for i, cliente in enumerate(clientes):
                print(i, "-", cliente["nome"], f"({cliente['idade']})")
#esta linha edita  
    if o =='3':
        print(i, "-", cliente["nome"], f"({cliente['idade']})")
        p=int(input('Qual,Cliente quer editar ?'))
        if p >= 0 and p < len(clientes):
            ni = input('qual voce quer editar? nome ou idade ? ').lower()
            if ni == 'nome':
                nome = input('Digite um novo nome: ')
                clientes[p]["nome"] = nome
            if ni == 'idade':
                idade = int(input('Digite a nova idade '))
                clientes[p]["idade"] = idade
        else:
            print('valor invalido')
#esta linha exclui
    if o == '4':
        for i, cliente in enumerate(clientes):
                        print(i, "-", cliente["nome"], f"({cliente['idade']})")
        ic=int(input('Qual cliente quer excluir ? ')
        if ic >=0 and ic <len(clientes):
            del (clientes[ic]))
            print('Cliente Removido com sucesso ')
        else:
            print('Induce invalido!!')
#isso aqui so sai do programa 
    if o == '5':
        break
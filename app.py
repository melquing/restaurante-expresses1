import os

restaurantes = [{'nome':'Sushi Vaz', 'categoria':'Japonesa', 'ativo':False}, 
                {'nome':'Casa da Mãe Joana', 'categoria':'Brasileira', 'ativo':True},
                {'nome':'Cantina', 'categoria':'Italiana', 'ativo':False}]

def exibir_nome_do_programa():
    '''projeta nome do App'''
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""")

def exibir_opcoes():
    '''projeta as opções possiveis
    
    Outputs: Lista de opções
    '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alterar status do restaurante')
    print('4. Sair\n')

def finalizar_app():
    '''finaliza o App
    
    outputs: Mensagem de encerramento
    '''
    exibir_subtitulo('Finalizando o app')

def voltar_ao_menu_principal():
     '''retorna ao menu de opções
     
     Input: qualquer tecla para retornar
     ''' 
     input('\nDigite uma tecla para voltar ao menu principal ')
     main()

def opcao_invalida():
    '''informa que a opção é invalida e retorna ao menu inicial'''
    print('Opção Invalida \n')
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    '''configura o subtitulo, mostrando o titulo da opção digitada'''
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    '''cadastra novo restaurante
    
    Inputs: 
    - Nome do restaurante
    - Categoria

    Outputs:
    - adiciona um novo restaurante a lista de restaurantes

    '''
    exibir_subtitulo('Lista de Restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite a categoria do {nome_do_restaurante}: ')
    dados_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria, 'ativo':False}
    restaurantes.append(dados_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    '''organiza e lista em ordem os restaurantes cadastrados e seu status atual
    
    Outputs: Lista de Restaurantes
    '''
    exibir_subtitulo('Lista de Restaurantes')
    
    print(f'{'Nome do Restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | {'Status'}')
    print('___________________________________________________________\n')
    for restaurate in restaurantes:
        nome_restaurante = restaurate['nome']
        categoria = restaurate['categoria']
        ativo = 'ativo' if restaurate['ativo'] else 'desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu_principal()

def alterar_estado_restaurante():
    '''altera status do restaurante de ativo ou desativado'''
    exibir_subtitulo('Alterar estado do Restaurante \n')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
            print('O restaurante não foi encontrado')   

    voltar_ao_menu_principal()    

def escolher_opcao():
    '''valida a opção selecionada e aciona função correspondente
    
    Input: numero da opção desejada
    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1: 
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2: 
            print('Lista restaurantes: \n')
            listar_restaurantes()
        elif opcao_escolhida == 3: 
            alterar_estado_restaurante()
        elif opcao_escolhida == 4: 
            finalizar_app()
        else: 
            opcao_invalida()
    except:
        opcao_invalida()       

def main():
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()
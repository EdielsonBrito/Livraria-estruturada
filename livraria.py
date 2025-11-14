#(import os)serve para importar o módulo os, que faz parte da biblioteca padrão do Python.
import os
#dicionário
livrarias = [
             {'nome':'Travessa','categora':'Romance','ativo':False},
             {'nome':'Saraiva','categoria':'Terror','ativo':True},
             {'nome':'Abril','categoria':'Contos','ativo':True}
             ]

#definir função
def nome_programa():
    #A print()função imprime a mensagem
    print('Livraria da travessa')

#definir função
def definir_opcoes():
    #Mostra as opções do menu principal para o usuário escolher o que quer fazer.
    #A print()função imprime a mensagem
    print('1.Cadastrar livraria')
    print('2.Listar livraria')
    print('3.Ativar livraria')
    print('4.Sair do aplicativo\n')

def finalizar_app():
    exibir_subtitulo('finalizar app')

#definir função
def voltar_ao_menu_principal():
    #A input()função permite a entrada do usuário.
    #Usa input() para pausar a execução até o usuário apertar uma tecla.
    #Depois chama main() novamente, reiniciando o menu principal.
    #É uma forma simples de “voltar ao início”.
    input('\nDigite uma tecla para voltar ao menu principal: ')
    main()

#definir função
def opcao_invalida():
    #A print()função imprime a mensagem
    print('opção invalida!\n')
    #A input()função permite a entrada do usuário.
    input('Digite uma tecla para voltar ao menu principal!')
    main()

#definir função
def exibir_subtitulo(texto):
    #Usa os.system('cls') para limpar a tela do terminal no Windows.
    #Poderia ser usada para deixar o visual mais limpo antes de exibir novos conteúdos.
    #(Mas ela ainda não está sendo usada no código.)
    os.system('cls')
    linha = '*'*(len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

#definir função
def sair_do_aplicativo():
    exibir_subtitulo
    
    os.system('cls')
    #A print()função imprime a mensagem
    print('sair do aplicativo\n')

#definir função
def cadastrar_livraria():
    #Limpa a tela e mostra o título.
    #Usa input() para coletar o nome e a categoria da livraria.
    #Cria um dicionário com as informações da livraria.
    #Adiciona o dicionário à lista livrarias.
    #Mostra uma mensagem de confirmação e retorna ao menu.
    os.system('cls')
    #A print()função imprime a mensagem
    print('Cadastrar livraria')
    nome_livraria = input(f'Digite o nome da nova livraria: ')
    categoria = input (f'Digite o nome da categoria {nome_livraria}: ' )
    livrarias.append(nome_livraria)
    dados_livraria = {'nome':nome_livraria, 'categora': categoria, 'atvo':False}
    livrarias.append(dados_livraria)
    #A print()função imprime a mensagem
    print(f'A livraria {nome_livraria} foi cadastrado com sucesso\n')
    #A input()função permite a entrada do usuário.
    input('Digite uma tecla para voltar ao menu principal!')
    main()

#definir função
def listar_livraria():
    
    os.system('cls')
    #A print()função imprime a mensagem
    print('Cadastrar novas livrarias')
    #para cada livraria na lista livrarias
    for livraria in livrarias:
        nome_livraria = livraria['nome']
        categoria = livraria['categoria']
        ativo = 'ativado' if livraria['ativo'] else 'desativado'
        print(f'- {nome_livraria}|{categoria}|{ativo}')
        print(f'-{livraria}')
    #A input()função permite a entrada do usuário.    
    input('Digite uma tecla para voltar ao menu principal!')
    main()
    voltar_ao_menu_principal()
    
#definir função  
def ativar_livraria():
   
   nome_livraria = input('\n Digite o nome da livraria que deseja cadastrar')
   livraria_encontrada = False
   #para cada livraria na lista livrarias
   for livraria in livrarias:
    if nome_livraria == livraria['nome']:
        livraria_encontrada = True
        livraria['ativo'] = not livraria['ativo']
        mensagem = f'A concessionaria {nome_livraria} foi ativado com sucesso' if livraria['ativo'] else f'O restaurante {nome_livraria} foi desativado com sucesso'
        print(mensagem)
        #A input()função permite a entrada do usuário.
        input('Digite uma tecla para voltar ao menu principal!')
        main()
    voltar_ao_menu_principal()

#definir função
def escolher_opcoes():
    try:
        opcao_escolhhida = int(input('Escolher uma opcão:'))
        #print(f'Você escolha a opção', {opcao_escolhida})
        #opção_escolhida = int(opção_escolhida)
        #print(opção_escolhida ==1)
        #print(type(opção_escolhida))
        #print(type(1))
        
        if opcao_escolhhida ==1:
            print('Cadastrar livraria ')
            cadastrar_livraria()
        elif opcao_escolhhida ==2:
            print('Listar livraria ')
            listar_livraria()
        elif opcao_escolhhida ==3:
            print('Ativar livraria ')
            ativar_livraria()
        elif opcao_escolhhida ==4:
            print('Sair')
        else:
            opcao_invalida()
    except:
            opcao_invalida()
    #Recebe a escolha do usuário e chama a função correspondente.
    #Usa try/except para evitar erro se o usuário digitar algo que não seja número.

#definir função
def main():
    os.system('cls')
    nome_programa()
    definir_opcoes()
    escolher_opcoes()
    #Limpa a tela.
    #Exibe o nome do programa.
    #Mostra o menu.
    #Espera o usuário escolher uma opção.

if __name__ == '__main__':
        main()
#Esse trecho garante que main()
#só será executada quando o arquivo for rodado diretamente (não quando importado por outro módulo).
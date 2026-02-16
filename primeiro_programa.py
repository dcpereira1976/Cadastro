#Criando o esqueleto de nosso sistema de cadastro
#Definindo o menu principal
print('\nMenu Inicial:  ')
print('1 - Cadastrar Cliente')
print('2 - Listar Clientes')
print('3 - Alterar Cliente')
print('4 - Remover Cliente')
print('5 - Sair')

#Definindo a variável opção para armazenar a escolha
opcao = input('Escolha um opção:    ')

#Analizando a opção com um bloco if else
if opcao =='1':
    print('Opção de Cadastrar Cliente Selecionada. ')
elif opcao =='2':
    print('Opção de Listar Clientes Selecionada. ')
elif opcao =='3':
    print('Opção de Alterar Cliente Selecionada ')
elif opcao == '4':
    print('Opção de Remover Cliente Selecionada ')
else:
    print('Saindo do Sistema. Até mais! ')

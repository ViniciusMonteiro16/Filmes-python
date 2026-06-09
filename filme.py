print("Digite seu nome: ")
nome = input()
print("Digite seu CPF: ")
cpf = input()
print("Digite sua idade")
idade = int(input())
print("Digite seu plano: ")
plano = input().upper()
if plano == "BRONZE":
    print("Filmes dísponiveis:  \nForrest Gump, \nToy Story, \nO Rei Leão, \nJurassic Park, \nTitanic, \nHarry Potter e a Pedra Filosofal, \nDe Volta para o Futuro ")
elif plano == "PRATA":
    print("Filmes dísponiveis:  \nForrest Gump, \nToy Story, \nO Rei Leão, \nJurassic Park, \nTitanic, \nHarry Potter e a Pedra Filosofal, \nDe Volta para o Futuro, \nMatrix, \nGladiador, \n Os Vingadores " )
elif plano == "OURO":
    print("Filmes dísponiveis:  \nForrest Gump, \nToy Story, \nO Rei Leão, \nJurassic Park, \nTitanic, \nHarry Potter e a Pedra Filosofal, \nDe Volta para o Futuro, \nMatrix, \nGladiador,  \nOs Vingadores, \nInterestelar, \nClube da Luta, \nA Origem " )
if idade >=18:
    print("O Exorcista \nIt — A Coisa")

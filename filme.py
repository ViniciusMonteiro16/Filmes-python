print("Digite seu nome: ")
nome = input()
print("Digite seu CPF: ")
cpf = input()
print("Digite sua idade")
idade = int(input())
print("Digite seu plano: ")
plano = input().upper()
if plano == "BRONZE":
    print("Filmes dísponiveis:  Forrest Gump, Toy Story, O Rei Leão, Jurassic Park, Titanic, Harry Potter e a Pedra Filosofal, De Volta para o Futuro ")
elif plano == "PRATA":
    print("Filmes dísponiveis:  Forrest Gump, Toy Story, O Rei Leão, Jurassic Park, Titanic, Harry Potter e a Pedra Filosofal, De Volta para o Futuro, Matrix, Gladiador e Os Vingadores " )
elif plano == "OURO":
    print("Filmes dísponiveis:  Forrest Gump, Toy Story, O Rei Leão, Jurassic Park, Titanic, Harry Potter e a Pedra Filosofal, De Volta para o Futuro, Matrix, Gladiador e Os Vingadores, Interestelar, Clube ds Luta, A Origem " )
if idade >=18:
    print("O Exorcista e It — A Coisa")

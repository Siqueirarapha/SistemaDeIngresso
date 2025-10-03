from datetime import datetime
import pandas as pd

# Lista de filmes
filmes = [
    {"nome": "Vingadores - Ultimato", "idademinima": 14, "categoria": "Ação"},
    {"nome": "Toy Story 4", "idademinima": 0, "categoria": "Desenho"},
    {"nome": "It - A Coisa", "idademinima": 16, "categoria": "Terror"},
    {"nome": "Pica-Pau: O Filme", "idademinima": 0, "categoria": "Desenho"},
    {"nome": "A Freira", "idademinima": 16, "categoria": "Terror"},
    {"nome": "O Rei Leão", "idademinima": 0, "categoria": "Desenho"},
    {"nome": "Deadpool", "idademinima": 18, "categoria": "Ação"},
    {"nome": "It - A Coisa 2", "idademinima": 16, "categoria": "Terror"},
    {"nome": "Velozes e Furiosos: Hobbs & Shaw", "idademinima": 14, "categoria": "Ação"},
    {"nome": "Annabelle 3: De Volta para Casa", "idademinima": 16, "categoria": "Terror"},
]

#__________________________
#__________________________
#__________________________


VALOR_INGRESSO = 20.0
DESCONTO = 50  # %

# Criar DataFrame
df = pd.DataFrame(filmes)

# Função para calcular idade
def calcular_idade(data_nascimento):
    hoje = datetime.today()
    idade = hoje.year - data_nascimento.year
    if (hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day):
        idade -= 1
    return idade

# Função para solicitar data de nascimento válida
def pedir_data_nascimento():
    while True:
        data_str = input("Qual é sua data de nascimento? (DDMMAAAA): ")
        try:
            data = datetime.strptime(data_str, "%d%m%Y")
            return data
        except ValueError:
            print("Data inválida! Digite no formato DDMMAAAA.")

# Função para mostrar filmes disponíveis para a idade
def mostrar_filmes(idade):
    df_disponiveis = df[df['idademinima'] <= idade]
    if df_disponiveis.empty:
        print("Infelizmente, não há filmes disponíveis para a sua idade.")
        return df_disponiveis
    print("\nFilmes disponíveis para você:")
    print(df_disponiveis[['nome','categoria','idademinima']])
    return df_disponiveis

# Função para escolher filme apenas entre os disponíveis
def escolher_filme_disponivel(df_disponiveis):
    indices = df_disponiveis.index.tolist()
    while True:
        try:
            opcao = int(input("Escolha o número do filme que deseja assistir: "))
            if opcao in indices:
                return filmes[opcao]
            else:
                print("Opção inválida! Escolha um número da lista exibida.")
        except ValueError:
            print("Digite um número válido.")

# Função para calcular valor com desconto
def calcular_valor(idade):
    if idade < 18 or idade >= 60:
        valor = VALOR_INGRESSO * (1 - DESCONTO / 100)
        print(f"Você tem direito a um desconto de {DESCONTO}%! Valor: R$ {valor:.2f}")
    else:
        valor = VALOR_INGRESSO
        print(f"Valor do ingresso: R$ {valor:.2f}")
    return valor

# --- Programa principal ---
print("Olá, seja bem-vindo ao cinema!")
nome = input("Qual é o seu nome? ")

data_nascimento = pedir_data_nascimento()
idade = calcular_idade(data_nascimento)
print(f"{nome}, você tem {idade} anos.")

# Mostrar filmes disponíveis para a idade
df_disponiveis = mostrar_filmes(idade)

if df_disponiveis.empty:
    print("Volte mais tarde quando houver filmes disponíveis para a sua idade.")
else:
    filme_escolhido = escolher_filme_disponivel(df_disponiveis)
    calcular_valor(idade)
    print(f"Você pode assistir ao filme '{filme_escolhido['nome']}'.")

print(f"Obrigado {nome}, volte sempre! 🍿")

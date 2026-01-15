from dados_gentilicos import gentilicos
import unicodedata

def normalizar(texto):
    texto = texto.strip().lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto

def pedir_dados():
    nome = input("Olá! me diga qual o seu nome? ")
    
    while not nome.replace(" ", "").isalpha():
        print("Por favor, insira um nome válido.")
        nome = input("Qual o seu nome? ")
    nome = nome.title()

    idade = input(f"Muito prazer, {nome}! Agora me diga quantos anos você tem? ")
    while True:
        try:
            idade = int(idade)
            break
        except ValueError:
            print("Por favor, insira uma idade válida.")
            idade = input("Quantos anos você tem? ")

    return nome, idade

def maior_de_idade(idade):
    return idade >= 18

def pedir_estado():
    while True:
        estado_input = input("Boa! você tem idade suficiente. Agora me diga, em qual estado você mora? ")
        estado_normal = normalizar(estado_input)
        if estado_normal in gentilicos:
            return estado_normal
        else:
            print("Desculpe, não reconheço esse estado. Digite o nome completo ou a UF do estado.")

def mensagem_final(nome, de_maior, estado):
    if de_maior:
        gentilico = gentilicos[estado]
        print(f"Boa {nome}! Você é maior de idade e pode transmitir sua energia sendo {gentilico}.")
    else:
        print(f"Opa {nome}! Você ainda é menor de idade, infelizmente tente novamente depois de algum tempo.")

def main():
    nome, idade = pedir_dados()
    de_maior = maior_de_idade(idade)
    estado = None

    if de_maior:
        estado = pedir_estado()

    mensagem_final(nome, de_maior, estado)

if __name__ == "__main__":
    main()
"""Função de cálculo de média"""
def media(p1,p2):
    media = (p1+(2*p2))/3
    return media

"""Função para dizer a situação do aluno de acordo com a média"""
def situacao(media):
    return "Aprovado" if media >= 5 else "P3"

alunos = []

while True:
    try:
        quantidade = int(input("Quantos alunos deseja cadastrar? "))
        if quantidade > 0:
            break
        else:
            print("Erro. Coloque uma quantidade positiva.")
    except ValueError:
        print("Valor inválido, tente apenas números.")

for i in range(quantidade):
    
    print(f"\nAluno {i+1}")
    
    while True:
        nome = input("Nome: ").strip().title()
        if nome.replace(" ", "").isalpha() and len(nome) > 0:
            break
        else:
            print("Nome inválido, digite apenas letras.")
    
    
    while True:
        try:
            p1 = float(input("P1: "))
            if p1 >= 0 and p1 <= 10:
                break
            else: 
                print("Nota inválida. Digite um valor de 0 a 10.")
        except ValueError:
            print("Valor inválido, tente apenas números.")
    
    while True:
        try:
            p2 = float(input("P2: "))
            if p2 >= 0 and p2 <= 10:
                break
            else:
                print("Nota inválida. Digite uma nota de 0 a 10.")
        except ValueError:
            print("Valor inválido, tente apenas números.")
    
    nota_final = media(p1,p2)
    status_aluno = situacao(nota_final)
    
    dados_do_aluno = {
        "nome": nome,
        "media": nota_final,
        "situacao": status_aluno,
    }

    alunos.append(dados_do_aluno)

print(f"\nLista de Alunos")
for aluno in alunos:
    print(f"\nAluno: {aluno['nome']}")
    print(f"Situação: {aluno['situacao']}")
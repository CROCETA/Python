import pandas as pd
import random

nomes_m = ["João","Carlos","Ricardo","Bruno","Fernando","Mateus","Lucas","Tiago","André","Felipe"]
nomes_f = ["Ana","Beatriz","Marina","Julia","Fernanda","Camila","Larissa","Paula","Amanda","Letícia"]
sobrenomes = ["Silva","Santos","Oliveira","Souza","Pereira","Costa","Rodrigues","Almeida","Nascimento","Lima","Rubeniano"]
cargos = ["Analista de Dados","Gerente de Projetos","Desenvolvedor","Designer UX","Recursos Humanos","Vendedor","Coordenador","Estagiário","Diretor"]

dados = []

for i in range(500):
    sexo = random.choice(["Masculino","Feminino"])
    if sexo == "Masculino":
        nome = random.choice(nomes_m)
    else:
        nome = random.choice(nomes_f)
    sobrenome = random.choice(sobrenomes)
    nome_completo = nome + " " + sobrenome
    cargo = random.choice(cargos)
    if i % 20 == 0:
        salario = 0
    else:
        salario = random.randint(2500,15000)
    dados.append([nome_completo,cargo,salario,sexo])

df = pd.DataFrame(dados, columns=["Nome","Cargo","Salário","Sexo"])

df.to_csv("tabela_funcionarios_500.csv", index=False, encoding="utf-8-sig")

print("Tabela criada")

maior = df["Salário"].max()
media = round(df["Salário"].mean(),2)
desvio = round(df["Salário"].std(),2)

media_f = round(df[df["Sexo"]=="Feminino"]["Salário"].mean(),2)
media_m = round(df[df["Sexo"]=="Masculino"]["Salário"].mean(),2)

print("Maior salario:",maior)
print("Media salario:",media)
print("Desvio padrao:",desvio)
print("Media feminino:",media_f)
print("Media masculino:",media_m)

nome = input("Digite um nome para buscar: ")

resultado = df[df["Nome"].str.contains(nome,case=False)]

if len(resultado)>0:
    print(resultado[["Nome","Salário"]])
else:
    print("Nome nao encontrado")
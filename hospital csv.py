import csv
import os

ARQUIVO = "pacientes_hospital.csv"

CAMPOS = [
    "ID_Paciente",
    "Nome",
    "Idade",
    "Sexo",
    "CPF",
    "Telefone",
    "Cidade",
    "Estado",
    "Especialidade",
    "Data_Entrada",
    "Status",
    "Valor_Conta"
]

# ==========================================
# UTILIDADES
# ==========================================

def linha():
    print("-" * 100)


def exibir(dados):

    if not dados:
        print("Nenhum paciente encontrado.")
        return

    linha()

    print(
        f"{'ID':<5}"
        f"{'NOME':<25}"
        f"{'IDADE':<8}"
        f"{'SEXO':<12}"
        f"{'CIDADE':<20}"
        f"{'STATUS':<15}"
    )

    linha()

    for d in dados:
        print(
            f"{d['ID_Paciente']:<5}"
            f"{d['Nome']:<25}"
            f"{d['Idade']:<8}"
            f"{d['Sexo']:<12}"
            f"{d['Cidade']:<20}"
            f"{d['Status']:<15}"
        )

    linha()


def ler_csv():

    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


def salvar_csv(dados):

    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:

        writer = csv.DictWriter(
            arquivo,
            fieldnames=CAMPOS
        )

        writer.writeheader()
        writer.writerows(dados)


# ==========================================
# OPERAÇÕES
# ==========================================

def criar():

    dados = []

    while True:

        print("\nNOVO PACIENTE")

        paciente = {
            "ID_Paciente": input("ID: "),
            "Nome": input("Nome: "),
            "Idade": input("Idade: "),
            "Sexo": input("Sexo: "),
            "CPF": input("CPF: "),
            "Telefone": input("Telefone: "),
            "Cidade": input("Cidade: "),
            "Estado": input("Estado: "),
            "Especialidade": input("Especialidade: "),
            "Data_Entrada": input("Data de Entrada: "),
            "Status": input("Status: "),
            "Valor_Conta": input("Valor da Conta: ")
        }

        dados.append(paciente)

        continuar = input("Continuar? (s/n): ")

        if continuar.lower() != "s":
            break

    salvar_csv(dados)

    print("\nArquivo criado com sucesso!")


def visualizar():

    dados = ler_csv()

    if dados:
        exibir(dados)
    else:
        print("Arquivo vazio.")


def adicionar():

    dados = ler_csv()

    print("\nADICIONAR PACIENTE")

    novo = {
        "ID_Paciente": input("ID: "),
        "Nome": input("Nome: "),
        "Idade": input("Idade: "),
        "Sexo": input("Sexo: "),
        "CPF": input("CPF: "),
        "Telefone": input("Telefone: "),
        "Cidade": input("Cidade: "),
        "Estado": input("Estado: "),
        "Especialidade": input("Especialidade: "),
        "Data_Entrada": input("Data de Entrada: "),
        "Status": input("Status: "),
        "Valor_Conta": input("Valor da Conta: ")
    }

    dados.append(novo)

    salvar_csv(dados)

    print("Paciente adicionado!")


def filtrar():

    dados = ler_csv()

    campo = input("""
Campo para busca:
Nome
Cidade
Status
Especialidade

Digite: """).strip()

    valor = input("Buscar: ").lower()

    filtrados = [
        d for d in dados
        if valor in d.get(campo, "").lower()
    ]

    exibir(filtrados)


def editar():

    dados = ler_csv()

    exibir(dados)

    i = int(input("Número do registro: "))

    if i >= len(dados):
        print("Registro inválido.")
        return

    print("\nEDITAR PACIENTE")

    dados[i]["Nome"] = input("Novo nome: ")
    dados[i]["Cidade"] = input("Nova cidade: ")
    dados[i]["Status"] = input("Novo status: ")

    salvar_csv(dados)

    print("Paciente atualizado!")


def remover():

    dados = ler_csv()

    exibir(dados)

    i = int(input("Número do registro: "))

    if i >= len(dados):
        print("Registro inválido.")
        return

    removido = dados.pop(i)

    salvar_csv(dados)

    print(f"Paciente {removido['Nome']} removido!")


# ==========================================
# MENU
# ==========================================

def menu():

    while True:

        print("""

=========== MENU ===========
1 - Criar CSV
2 - Visualizar pacientes
3 - Adicionar paciente
4 - Filtrar pacientes
5 - Editar paciente
6 - Remover paciente
0 - Sair
============================
""")

        op = input("Escolha: ")

        if op == "1":
            criar()

        elif op == "2":
            visualizar()

        elif op == "3":
            adicionar()

        elif op == "4":
            filtrar()

        elif op == "5":
            editar()

        elif op == "6":
            remover()

        elif op == "0":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


# ==========================================
# EXECUÇÃO
# ==========================================

if __name__ == "__main__":
    menu()

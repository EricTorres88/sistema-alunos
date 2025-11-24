# app.py

def cadastrar_aluno(lista_alunos, nome, idade):
    aluno = {
        "nome": nome,
        "idade": idade
    }
    lista_alunos.append(aluno)
    return aluno


def listar_alunos(lista_alunos):
    return lista_alunos


def atualizar_aluno(lista_alunos, nome, nova_idade):
    for aluno in lista_alunos:
        if aluno["nome"] == nome:
            aluno["idade"] = nova_idade
            return aluno
    return None


# Execução simples (modo de teste manual)
if __name__ == "__main__":
    alunos = []

    cadastrar_aluno(alunos, "João", 25)
    cadastrar_aluno(alunos, "Ana", 22)

    print("Alunos cadastrados:", listar_alunos(alunos))

    atualizar_aluno(alunos, "Ana", 23)
    print("Após atualização:", listar_alunos(alunos))

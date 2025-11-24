from app import cadastrar_aluno, listar_alunos, atualizar_aluno

def test_cadastro_regressao():
    alunos = []
    cadastrar_aluno(alunos, "João", 25)
    assert len(alunos) == 1
    assert alunos[0]["nome"] == "João"

def test_listagem_regressao():
    alunos = [{"nome": "Ana", "idade": 22}]
    lista = listar_alunos(alunos)
    assert len(lista) == 1
    assert lista[0]["nome"] == "Ana"

def test_atualizacao_regressao():
    alunos = [{"nome": "Paulo", "idade": 20}]
    atualizar_aluno(alunos, "Paulo", 21)
    assert alunos[0]["idade"] == 21

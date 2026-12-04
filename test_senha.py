from senha import avaliar, gerar


def test_senha_fraca():
    nota, dicas = avaliar("abc")
    assert nota <= 1 and dicas


def test_senha_forte():
    nota, dicas = avaliar("T9#kLp2$vQx!mZ7w")
    assert nota == 4 and dicas == []


def test_deteccao_sequencia():
    _, dicas = avaliar("Xk#qwerty9Lp!zM")
    assert any("sequências" in d for d in dicas)


def test_tamanho_gerado():
    assert len(gerar(20)) == 20


def test_gerada_nota_4():
    for _ in range(20):
        assert avaliar(gerar())[0] == 4

import argparse
import re
import secrets
import string

SEQUENCIAS = ["123", "234", "345", "456", "567", "678", "789", "abc", "bcd", "cde", "def", "qwerty", "asdf", "senha"]


def tem_sequencia(senha):
    baixa = senha.lower()
    if any(s in baixa for s in SEQUENCIAS):
        return True
    return re.search(r"(.)\1\1", senha) is not None


def avaliar(senha):
    dicas = []
    pontos = 0
    if len(senha) >= 12:
        pontos += 1
    else:
        dicas.append("Use pelo menos 12 caracteres.")
    tipos = [
        (r"[A-Z]", "Adicione letras maiúsculas."),
        (r"[a-z]", "Adicione letras minúsculas."),
        (r"\d", "Adicione dígitos."),
        (r"[^\w\s]|_", "Adicione símbolos."),
    ]
    variedade = 0
    for padrao, dica in tipos:
        if re.search(padrao, senha):
            variedade += 1
        else:
            dicas.append(dica)
    pontos += variedade // 2 + (1 if variedade == 4 else 0)
    if tem_sequencia(senha):
        pontos -= 1
        dicas.append("Evite sequências óbvias e caracteres repetidos.")
    else:
        pontos += 1
    return max(0, min(4, pontos)), dicas


def gerar(tamanho=16):
    tamanho = max(tamanho, 4)
    while True:
        grupos = [string.ascii_uppercase, string.ascii_lowercase, string.digits, "!@#$%&*?-_+="]
        todos = "".join(grupos)
        chars = [secrets.choice(g) for g in grupos]
        chars += [secrets.choice(todos) for _ in range(tamanho - 4)]
        secrets.SystemRandom().shuffle(chars)
        senha = "".join(chars)
        if not tem_sequencia(senha):
            return senha


def main():
    p = argparse.ArgumentParser(description="Avalia e gera senhas")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("avaliar")
    a.add_argument("senha")
    g = sub.add_parser("gerar")
    g.add_argument("--tamanho", type=int, default=16)
    args = p.parse_args()
    if args.cmd == "avaliar":
        nota, dicas = avaliar(args.senha)
        print(f"Nota: {nota}/4")
        for d in dicas:
            print(f"- {d}")
    else:
        print(gerar(args.tamanho))


if __name__ == "__main__":
    main()

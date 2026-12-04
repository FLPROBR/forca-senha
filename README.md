# Força de Senha

![CI](https://github.com/FLPROBR/forca-senha/actions/workflows/ci.yml/badge.svg)

Avaliador de força e gerador de senhas seguras em Python.

## Funcionalidades
- Nota de 0 a 4 com dicas de melhoria (tamanho, maiúsculas, minúsculas, dígitos, símbolos e sequências óbvias)
- Gerador com `secrets`, garantindo ao menos um caractere de cada tipo
- CLI com argparse

## Instalação
pip install -r requirements.txt

## Uso
```
python senha.py avaliar "<senha>"
python senha.py gerar --tamanho 20
```

## Exemplo de saída
```
$ python senha.py avaliar "abc123"
Nota: 0/4
- Use pelo menos 12 caracteres.
- Adicione letras maiúsculas.
- Adicione símbolos.
- Evite sequências óbvias e caracteres repetidos.

$ python senha.py avaliar "T9#kLp2$vQx!mZ7w"
Nota: 4/4

$ python senha.py gerar --tamanho 20
lR0z9?29AmcczFZ$B5=Z
```

## Testes
pytest -q

## Relação com o curso
Aplica conceitos de segurança da informação e boas práticas de autenticação, avaliando e gerando senhas robustas.

## Autor
Filipe Ribeiro de Oliveira — [@FLPROBR](https://github.com/FLPROBR)

# Leia uma frase e mostre:
# A palavra mais longa e a mais curta.
# A quantidade total de palavras digitadas.
# Dica: use split().

frase = input("Digite qualquer frase: ")
separar = frase.split()
maior = max(separar, key=len)
menor = min(separar, key=len)
quant = len(separar)
print(f"{frase} -> Palavra mais longa:{maior}, Menor palavra:{menor}, Quantidade de palavras:{quant}")
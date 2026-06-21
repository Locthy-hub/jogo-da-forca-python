import random

palavras = [
    "python",
    "computador",
    "programacao",
    "desenvolvimento",
    "internet",
    "algoritmo"
]

palavra = random.choice(palavras)
letras_descobertas = ["_"] * len(palavra)
tentativas = 6
letras_usadas = []

print("=== MEOW UWU JOGO DA FORCA === MEOW UWU")

while tentativas > 0 and "_" in letras_descobertas:
    print("\nPalavra:", " ".join(letras_descobertas))
    print("Letras usadas:", ", ".join(letras_usadas))
    print("Tentativas restantes:", tentativas)

    letra = input("Digite uma letra: ").lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas uma letra!")
        continue

    if letra in letras_usadas:
        print("Você já tentou essa letra!")
        continue

    letras_usadas.append(letra)

    if letra in palavra:
        for i in range(len(palavra)):
            if palavra[i] == letra:
                letras_descobertas[i] = letra
        print("Acertou!!")
    else:
        tentativas -= 1
        print("ERROU!")

if "_" not in letras_descobertas:
    print("\nParabéns! Você venceu!")
    print("A palavra era:", palavra)
else:
    print("\nGame OVER, quen quen perdeu bobinho >.0!")
    print("A palavra era:", palavra)
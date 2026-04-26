from modelo import predecir

tests = [
    ("no tengo wifi", "red"),
    ("ordenador muy lento", "rendimiento"),
    ("no puedo entrar", "login"),
    ("pantalla negra", "hardware")
]

aciertos = 0

for texto, esperado in tests:
    pred = predecir(texto)
    print(texto, "->", pred)

    if pred == esperado:
        aciertos += 1

print("\nPrecisión:", aciertos / len(tests) * 100, "%")
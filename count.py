from collections import Counter

def main():
    ruta = "./Vibrio_cholerae.txt"

    with open(ruta, "r", encoding="utf-8") as f:
        texto = f.read()

    conteo = Counter(texto)

    for caracter, cantidad in conteo.items():
        print(f"{caracter}: {cantidad}")

if __name__ == "__main__":
    main()
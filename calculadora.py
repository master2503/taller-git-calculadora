# Calculadora Básica Completa

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir por cero"
    return a / b

def main():
    print("Calculadora iniciada...")
    print("Suma 5 + 3 =", sumar(5, 3))
    print("Resta 10 - 2 =", restar(10, 2))

if __name__ == "__main__":
    main()
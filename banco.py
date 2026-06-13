import re

CLIENTES = {
    "73182639-0": {
        "nombre": "Ana López",
        "clave": "1234",
        "saldo": 500000
    },
    "86247777-4": {
        "nombre": "Pedro Soto",
        "clave": "5678",
        "saldo": 150000
    },
    "12345678-5": {
        "nombre": "Juan Pérez",
        "clave": "1415",
        "saldo": 120000000
    }
}
MAX_INTENTOS = 3

def calcular_dv(rut):
    aux = rut[::-1]
    factor = 2
    suma = 0
    for d in aux:
        suma += int(d) * factor
        factor += 1
        if factor > 7:
            factor = 2
    digito = 11 - (suma % 11)
    if digito == 11:
        return "0"
    elif digito == 10:
        return "K"
    else:
        return str(digito)

def validar_rut(rut):
    # Validamos el formato
    if not re.match(r"^\d{7,8}-[\dkK]$", rut):
        return False
    # Verificamos el DV
    [r, d] = rut.split("-")
    return d.upper() == calcular_dv(r)

def ingresar_clave():
    clave = input("Ingrese su clave (4 dígitos): ")
    if not re.match(r"^\d{4}", clave):
        return None
    return clave

respuesta = input("¿Es cliente nuevo? S/N")

if respuesta == "S":
    rut = input("Ingrese su RUT (ej: 12345678-9): ")
    if validar_rut(rut):
        ...

intentos = MAX_INTENTOS
while intentos >= 1:
    print(f"Intentos restantes: {intentos}")
    rut = input("Ingrese su RUT (ej: 12345678-9): ")
    if validar_rut(rut):
        if rut in CLIENTES:
            clave = ingresar_clave()
            if clave is not None:
                if CLIENTES[rut]["clave"] == clave:
                    print(f"✅ ¡Bienvenido/a, {CLIENTES[rut]["nombre"]}!")
                else:
                    print("❌ La clave no es correcta")
                    intentos -= 1
            else:
                print("❌ Clave inválida: La clave debe tener exactamente 4 dígitos.")
                intentos -= 1
        else:
            print("❌ El cliente NO existe")
            intentos -= 1
    else:
        print("❌ El rut NO es válido")
        intentos -= 1

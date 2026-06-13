# Ejercicio: Simulación de Cajero Automático (ATM)
**Asignatura:** FPY1101 – Fundamentos de Programación

---

## Contexto

Un banco necesita un programa en Python que simule el funcionamiento básico de un cajero automático. El sistema debe autenticar al cliente mediante su RUT y una clave numérica de 4 dígitos, y luego permitirle realizar operaciones sobre su cuenta.

---

## Requerimientos

### 1. Lista de clientes

El programa debe incluir un diccionario con al menos **3 clientes** con la siguiente estructura:

```python
clientes = {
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
    "87515547-4": {
        "nombre": "María Torres",
        "clave": "0000",
        "saldo": 1200000
    }
}
```

---

### 2. Autenticación

Implementar una función que solicite RUT y clave, y retorne los datos del cliente si la autenticación es exitosa, o `None` si se agotan los intentos.

- El cliente tiene **3 intentos**.
- Validar que el RUT tenga el formato correcto.
- Validar que el RUT sea válido.
- Validar que el RUT exista en el diccionario.
- Validar que la clave tenga exactamente 4 dígitos numéricos.
- Si falla los 3 intentos, el programa termina con un mensaje de bloqueo.
- Si las credenciales son correctas, mostrar un saludo con el nombre del cliente.

---

### 3. Menú principal

Una vez autenticado, mostrar un menú con las siguientes opciones:

```
================================
    BANCO PYTHON – MENÚ
================================
  1. Ver saldo
  2. Depositar dinero
  3. Retirar dinero
  4. Salir
================================
```

El menú debe repetirse hasta que el cliente elija **Salir**.

---

### 4. Operaciones

#### 4.1 Ver saldo
- Mostrar el saldo actual formateado con separador de miles y símbolo `$`.

#### 4.2 Depositar dinero
- Solicitar el monto a depositar.
- Validar que sea un número entero positivo.
- Actualizar el saldo.

#### 4.3 Retirar dinero
- Solicitar el monto a retirar.
- Validar que sea un número entero positivo.
- Validar que el saldo sea suficiente. Si no lo es, mostrar un error sin modificar el saldo.
- Si el saldo alcanza, descontarlo.

---

## Ejemplo de ejecución esperada

```
================================
      CAJERO AUTOMÁTICO
================================

Intentos restantes: 3
Ingrese su RUT (ej: 12345678-9): 73182639-0
Ingrese su clave (4 dígitos): abcd
❌ Clave inválida: La clave debe tener exactamente 4 dígitos.

Intentos restantes: 2
Ingrese su RUT (ej: 12345678-9): 73182639-0
Ingrese su clave (4 dígitos): 1234
✅ ¡Bienvenido/a, Ana López!

================================
    BANCO PYTHÓN – MENÚ
================================
  1. Ver saldo
  2. Depositar dinero
  3. Retirar dinero
  4. Salir
================================
Seleccione una opción: 2
Ingrese el monto a depositar: $100000
✅ Depósito exitoso. Nuevo saldo: $600,000

Seleccione una opción: 4
👋 Gracias por usar BANCO PYTHON. ¡Hasta pronto, Ana López!
```
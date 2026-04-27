# 🎮 Juego 3 en Raya en Python (POO) vs Máquina

## 📌 Descripción

Este proyecto implementa el clásico juego **3 en raya (Tic Tac Toe)** utilizando **Programación Orientada a Objetos (POO) en Python**.

El usuario juega contra la máquina en un tablero numerado del **1 al 9**, a través de una interfaz de consola con menú interactivo.

---

## 🚀 Características

* ✔ Programación orientada a objetos
* ✔ Menú interactivo
* ✔ Juego contra la máquina
* ✔ Tablero numerado del 1 al 9
* ✔ Validación de jugadas
* ✔ Detección de ganador
* ✔ Detección de empate
* ✔ Código modular y organizado

---

## 📁 Estructura del proyecto

```bash
3_en_raya/
│
├── main.py        # Punto de entrada
├── menu.py        # Menú interactivo
├── juego.py       # Lógica del juego
├── tablero.py     # Manejo del tablero
│
├── docs/
│   └── README.md  # Documentación
│
└── .gitignore
```

---

## ▶️ Cómo ejecutar el programa

### 1. Requisitos

* Tener instalado Python 3

Verificar instalación:

```bash
python --version
```

---

### 2. Ejecutar el proyecto

Ubícate en la carpeta del proyecto:

```bash
cd 3_en_raya
```

Ejecuta:

```bash
python main.py
```

o:

```bash
python3 main.py
```

---

## 🧠 Cómo funciona el juego

El tablero se representa de la siguiente manera:

```text
1 | 2 | 3
4 | 5 | 6
7 | 8 | 9
```

* El jugador usa **X**
* La máquina usa **O**
* El jugador ingresa un número del **1 al 9**
* La máquina responde automáticamente con una jugada aleatoria válida

---

## 🔄 Flujo del juego

1. Se muestra el menú
2. El usuario selecciona "Jugar"
3. El jugador realiza un movimiento
4. Se valida la jugada
5. Se verifica si hay ganador o empate
6. Juega la máquina
7. Se repite hasta que termine la partida

---

## 🧩 Clases utilizadas

### 🧱 Tablero

* Maneja el estado del tablero
* Verifica jugadas y ganador
* Controla espacios libres

### 🎯 Juego

* Controla la lógica del juego
* Maneja turnos (jugador vs máquina)

### 📋 Menu

* Interacción con el usuario
* Navegación del sistema

---

## 🤖 Lógica de la máquina

La máquina utiliza una lógica simple:

* Selecciona una casilla libre al azar

Esto permite un comportamiento básico pero funcional.

---

## 📌 Ejemplo de ejecución

```text
===== MENU =====
1. Jugar vs maquina
2. Instrucciones
3. Salir

Opcion: 1

Tu turno (1-9)
Posicion: 5
La maquina juega en: 2
```

---

## 📚 Conceptos aplicados

* Programación Orientada a Objetos (POO)
* Encapsulamiento
* Modularidad
* Validación de datos
* Uso de listas en Python

---

## 🏁 Conclusión

Este proyecto demuestra cómo estructurar un programa en Python utilizando buenas prácticas de desarrollo, separando responsabilidades en clases y archivos, y creando una aplicación interactiva funcional.

---

## 👨‍💻 Autor

Proyecto desarrollado como práctica de programación.

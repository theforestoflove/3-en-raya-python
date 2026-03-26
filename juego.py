from tablero import Tablero
import random


class Juego:

    def __init__(self):
        self.tablero = Tablero()
        self.turno = "X"   # jugador
        self.maquina = "O"

    def turno_maquina(self):

        libres = self.tablero.libres()
        pos = random.choice(libres)

        print("La maquina juega en:", pos)

        self.tablero.mover(pos, self.maquina)

    def jugar(self):

        while True:

            self.tablero.mostrar()

            # turno jugador
            print("Tu turno (X)")

            try:
                pos = int(input("Posicion 0-8: "))
            except:
                print("Entrada invalida")
                continue

            if pos < 0 or pos > 8:
                print("Fuera de rango")
                continue

            if not self.tablero.mover(pos, self.turno):
                print("Casilla ocupada")
                continue

            if self.tablero.ganador(self.turno):
                self.tablero.mostrar()
                print("Ganaste")
                break

            if self.tablero.lleno():
                self.tablero.mostrar()
                print("Empate")
                break

            # turno maquina
            self.turno_maquina()

            if self.tablero.ganador(self.maquina):
                self.tablero.mostrar()
                print("Gano la maquina")
                break

            if self.tablero.lleno():
                self.tablero.mostrar()
                print("Empate")
                break
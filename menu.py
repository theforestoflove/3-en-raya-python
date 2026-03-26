from juego import Juego

class Menu:

    def mostrar_menu(self):

        while True:

            print("\n===== MENU =====")
            print("1. Jugar")
            print("2. Instrucciones")
            print("3. Salir")

            op = input("Opcion: ")

            if op == "1":
                juego = Juego()
                juego.jugar()

            elif op == "2":
                self.instrucciones()

            elif op == "3":
                break

    def instrucciones(self):

        print("1 | 2 | 3")
        print("4 | 5 | 6")
        print("7 | 8 | 9")
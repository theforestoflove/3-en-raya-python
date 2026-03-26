class Tablero:

    def __init__(self):
        
        self.tablero = [" "] * 10

    def mostrar(self):

        print()
        print(self.tablero[1], "|", self.tablero[2], "|", self.tablero[3])
        print("--+---+--")
        print(self.tablero[4], "|", self.tablero[5], "|", self.tablero[6])
        print("--+---+--")
        print(self.tablero[7], "|", self.tablero[8], "|", self.tablero[9])
        print()

    def mover(self, pos, jugador):

        if self.tablero[pos] == " ":
            self.tablero[pos] = jugador
            return True

        return False

    def ganador(self, j):

        c = [
            [1,2,3],[4,5,6],[7,8,9],
            [1,4,7],[2,5,8],[3,6,9],
            [1,5,9],[3,5,7]
        ]

        for x in c:
            if self.tablero[x[0]] == j and \
               self.tablero[x[1]] == j and \
               self.tablero[x[2]] == j:
                return True

        return False

    def lleno(self):

        for i in range(1, 10):
            if self.tablero[i] == " ":
                return False

        return True

    def libres(self):

        lista = []

        for i in range(1, 10):
            if self.tablero[i] == " ":
                lista.append(i)

        return lista
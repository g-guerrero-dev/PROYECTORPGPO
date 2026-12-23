from inventario import Inventario

class Personaje:
    def __init__(self, nombre, salud, arma):
        self.nombre = nombre
        self.__salud = salud # privada: nadie puede modificarla directamente
        self.salud_maxima = salud
        self.arma = arma  #tiene un arma
        self.inventario = Inventario()   #tiene un inventario

    def consultar_salud(self):
        return self.__salud

    def atacar(self):
        daño = self.arma.usar()
        print(f"{self.nombre} causa {daño} de daño")

    def recibir_daño(self, cantidad):
        if cantidad < 0:
            return
        self.__salud = max(0,self.__salud - cantidad)
        print(f"{self.nombre} recibe {cantidad} de daño. Vida: {self.salud}")

    def curar(self, cantidad):
        if cantidad <0:
            return
        self.__salud = min(self.salud_maxima, self.__salud + cantidad)
        print(f"{self.nombre} recupera {cantidad} de vida. Vida: {self.salud}")

    def esta_vivo(self):
        return self.__salud > 0
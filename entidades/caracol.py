class Caracol:
    def __init__ (self, nombre, tamaño, color):
        self.nombre = nombre
        self.tamaño = tamaño
        self.color = color

    def caracolSaludar(self):
        return f"Hola soy {self.nombre} y soy de color {self.color}  @_y "
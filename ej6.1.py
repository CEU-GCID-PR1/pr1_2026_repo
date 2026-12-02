class Coche:
    def __init__(self, marca, color, motor):
        self.marca = marca
        self.color = color
        self.motor = motor

    def info(self):
        texto = "Marca: " + self.marca + "\nColor: " + self.color + "\nMotor: " + self.motor
        return texto

coche1 = Coche("BMW", "rojo", "V4")
coche2 = Coche("Porsche", "rosa", "911")

print(coche1.info())
print(coche2.info())
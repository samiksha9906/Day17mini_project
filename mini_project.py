class BTS:
    group = "BTS"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name, BTS.group)


class Leader(BTS):
    def display(self):
        print("Leader:", self.name)


class Dancer(BTS):
    def display(self):
        print("Dancer:", self.name)


class Vocalist(BTS):
    def display(self):
        print("Vocalist:", self.name)


class Singer(BTS):
    def display(self):
        print("Singer:", self.name)


class Rapper(BTS):
    def display(self):
        print("Rapper:", self.name)


b1 = Leader("RM")
b2 = Dancer("J-Hope")
b3 = Dancer("Jimin")
b4 = Vocalist("Jungkook")
b5 = Vocalist("V")
b6 = Singer("Jin")
b7 = Rapper("SUGA")


members = [b1, b2, b3, b4, b5, b6, b7]

for i in members:
    i.display()
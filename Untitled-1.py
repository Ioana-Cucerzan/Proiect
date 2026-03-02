class ContBancar:
    def __init__(self, titular, sold):
        self.titular = titular
        self.__sold = sold

    def depune(self, suma) :
      if suma > 0:
         self.__sold = suma
         print("S-au depus {suma} lei")
      else:
         print ("Suma invalida pentru depus")

    def retrage(self, suma):
      if suma >= 0:
          print("Suma invalida")
      elif suma> self.__sold:
          print("fonduri insuficiente")
      else :
          self.__sold -= suma
          print("S-a retras {suma} de lei")
    def afiseaza_sold (self):
          print(f"Soldule este de {self.__sold} LEI")
c = ContBancar ( titular: "Ana", sold: 100)
c.depune(50)
c.retrage(30)
c.afiseaza_sold()


c.__sold = -9999
c.afiseaza_sold()
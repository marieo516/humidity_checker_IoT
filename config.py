class Config:
    def __init__(self):
        self.low_hum_config = None
        self.high_hum_config = None
        
        self.settingsMenu()
    
    def settingsMenu(self):
            choice = input("\033[93mConfigurations d'humidité\n\033[96m1-Normal 2-Asthme 3-Personalisé\n\033[0mEntrez le chiffre correspondant : ")

            match (int(choice)):
                case 1:
                    self.low_hum_config = 30
                    self.high_hum_config = 60

                case 2:
                    self.low_hum_config = 30
                    self.high_hum_config = 50

                case 3:
                    low = int(input(f"\n\033[93mConfigurations personalisées\033[0m\nVeuillez entrer le niveau d'humidité bas (00%): "))
                    high = int(input(f"Veuillez entrer le niveau d'humidité haut (00%): "))

                    if (low > 0 and high < 100):
                        self.low_hum_config = low
                        self.high_hum_config = high
                    else:
                        self.settingsMenu()
                case _:
                    self.settingsMenu()
            
            print(f"\n\033[96mVos configurations d'humidité sont enregistrés entre \033[93m{self.low_hum_config}%\033[96m et \033[93m{self.high_hum_config}%\033[96m. La lumière jaune vous indiquera que l'humidité a atteint un pourcentage haut/bas, tandis que la lumière rouge vous indiquera lorsque le % a dépassé ce dernier de 10% et est donc trop haut/bas.\033[0m\n")
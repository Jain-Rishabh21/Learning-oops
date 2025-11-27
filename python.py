
class Mobilephone:
    def __init__(self,brand,model,battery):
        self.brand=brand
        self.model=model
        self.battery=battery

    def mobile(self,charge,use,show_status):
        self.charge="increase battery (max 100)"
        self.use="decrease battery "
        self.show_status=self.battery

brand=input()
model=input()
battery=input()
mobile1=Mobilephone(brand,model,battery)
mobile1.mobile(charge,use,show_status)


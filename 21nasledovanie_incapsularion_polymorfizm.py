class sneakers:
    brand = None    #__brand = None
    country = None   #__country = None инкапсуляция
    
    def __init__(self, brand, country):
        self.brand = brand
        self.country = country
    
    def get_info(self):
        print("brand:", self.brand, ",", "country:", self.country, ",", "model:", self.model, ",","size:", self.size, ",", "color:", self.color)


class nike(sneakers):
    model = None
    size = range(36,45)
    color = None

    def __init__(self, model, size, color, brand, country):
        super(nike, self).__init__(brand, country) #наследование
        self.model = model
        self.size = size
        self.color = color

class jordan(sneakers):
    model = None
    size = range(36,45)
    color = None

    def __init__(self, model, size, color, brand, country):
        super(jordan, self).__init__(brand, country)
        self.model = model
        self.size = size
        self.color = color

class saucony(sneakers):
    model = None
    size = range(36,45)
    color = None

    def __init__(self, model, size, color, brand, country):
        super(saucony, self).__init__(brand, country)
        self.model = model
        self.size = size
        self.color = color
        
    def get_info(self):
        #print("brand:", self.brand, ",", "country:", self.country, ",", "model:", self.model, ",","size:", self.size, ",", "color:", self.color)
        super().get_info()
        print("model:", self.model) #полиморфизм

model1 = nike("ambush", 43, "white", "nike", "usa")
model1.get_info()
model2 = jordan("11 low", 45, "black","jordan", "usa")
model2.get_info()
model3 = saucony("cohesion", 44, "grey", "saucony", "japan")
model3.get_info()
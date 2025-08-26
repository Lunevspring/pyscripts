class cat:
    name = None
    age = None
    color = None

    def __init__(self, name = None, age = None, color = None):
        self.set_data(name, age, color)
        self.get_data()

    def set_data(self, name = None, age = None, color = None):
        self.name = name
        self.age = age
        self.color = color

    def get_data(self):
        print(self.name,"-", "age:", self.age, "color:", self.color)
    
cat1 = cat("misha", 2, "white")
#cat1.set_data("misha", 2, "white")
cat1 = cat("tisha", 4)

cat2 = cat("shery", 2, "black")
#cat2.set_data("shery", 2, "black")

cat3 = cat("baksik", 8, "grey")
#cat3.set_data("baksik", 8, "grey")
#cat3 = cat()


#cat1.get_data(), cat2.get_data(),cat3.get_data()
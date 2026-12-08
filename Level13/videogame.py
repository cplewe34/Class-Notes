from product import Product

class Videogame(Product):
    def __init__ (self, name, price, platform, creator):
        self.platform = platform
        self.creator = creator
        super().__init__(name, price)

    def display_info(self):
        return f"{super().displayinfo()} | Platform: {self.platform} | Creator: {self.creator}"
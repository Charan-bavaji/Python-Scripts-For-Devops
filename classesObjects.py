class meta :
    def __init__(self,name,type):
        self.name = name
        self.type = type

    def brand(self):
        return f"{self.name} is a {self.type} brand"


insta = meta("Instagram","Social Media")
print(insta.brand())

facebook = meta("Facebook","Social Media")
print(facebook.brand())
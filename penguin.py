class Bird:

    def__init__(self):
       print("Bird is ready")

    def whoisThis(self):
        print("Bird")

    def swim(self):
        print("Swim faster")

class Penguin(bird):

    def __init__(self):
        super().__init__()
        print("Penguin is ready")

    def whoisThis(self):
        print("penguin")

    def run(self):
        print("RUn faster") 

peggy = Penguin()
penguin.whoisThis()
peggy.swim()
peggy.run()
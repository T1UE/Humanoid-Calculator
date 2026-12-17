from rich import print
from Basic.basic import Basic_Engine


class Humanoid_Calculator():
    def __init__(self):
        print("welcome to humanoid calculator")
    def Basic(self):
        self.expression = input("Calculate : ")
        Basic_Engine(self.expression)
    def Matrix(self):
        pass
    def Graphing(self):
        pass

run = Humanoid_Calculator()

run.Basic()



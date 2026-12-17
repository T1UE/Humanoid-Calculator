from rich import print
from Basic.basic import Basic_Engine
from Matrix.matrix import Matrix_Engine
import subprocess


class Humanoid_Calculator():
    def __init__(self):
        print("welcome to humanoid calculator")
    def Basic(self):
        self.expression = input("Calculate : ")
        Basic_Engine(self.expression)
    def Matrix(self):
        self.rows = int(input("Rows : "))
        self.columns = int(input("Columns : "))
        Matrix_Engine(self.rows, self.columns)

    def Graphing(self):
        pass

run = Humanoid_Calculator()

run.Basic()



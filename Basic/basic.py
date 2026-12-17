
symbols = ["+", "-", "*", "**", "/"]
expanded_expression = []

def Basic_Engine(expression):
    indexes = []
    for char in expression:
        if char in symbols:
            indexes.append(expression.index(char))

    expanded_expression = expression.split()
    if len(expanded_expression) <= len(indexes):
        print("Result : ", eval(expression))
    else:
        print("None")
    
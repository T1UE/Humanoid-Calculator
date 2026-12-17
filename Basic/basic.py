
symbols = ["+", "-", "*", "**", "/"]
expanded_expression = []

def Basic_Engine(expression):
    raw = str(expression).split("+")
    print(raw)
    indexes = []
    for char in expression:
        if char in symbols:
            indexes.append(expression.index(char))
    print(indexes)

    for index in indexes:
        # print(expression[index])
        expanded_expression.append(expression[:index])
        # expanded_expression.append(expression[index])
    print(expanded_expression)

# a = input("Expression : ")
a = "4848*4848+4848-838"
Basic_Engine(a)

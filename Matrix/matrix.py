from references import matrix_options
from determinant_operations import determinant_value

def Matrix_Engine(rows, columns):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(columns):
            element = int(input(f"[{i}][{j}] = "))
            if element == "":
                element = 0
            row.append(element)
        matrix.append(row)
    # print(matrix)
    for i in range(rows):
        for j in range(columns):
            try:
                print(int(matrix[i][j]), " ", end="")
            except:
                # print(matrix[i][j], " ", end="")
                print('diff case')
        print()
    print(matrix_options)
    choice = int(input("Enter your choice : "))
    if choice == 0:
        determinant_value(rows, columns, matrix)
        

Matrix_Engine(3, 3)
        
        


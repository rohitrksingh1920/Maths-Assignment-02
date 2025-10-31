#Write your name and roll number
# name = input("Enter your name:")
# rollNumber = int(input("Enter your roll number:"))

# print("Name:", name)
# print("Roll Number:", rollNumber)





# Define two vectors and add them
# vector1 = [1, 2, 3]
# vector2 = [4, 5, 6]

# # add the vectors
# result = [vector1[i] + vector2[i] for i in range(len(vector1))]

# print("Vector 1:", vector1)
# print("Vector 2:", vector2)
# print("Vector Addition Result:", result)





#Define two matrices, add and subtract them
# matrix1 = [[4, 5, 6],[1, 2, 3],[7, 8, 9]]
# matrix2 = [[9, 8, 7],[6, 5, 4],[3, 2, 1]]

# # Initialize empty matrices for results
# matrix_addition = []
# matrix_subtraction = []

# # Add the matrices using nested loops
# for i in range(len(matrix1)):
#     row_add = []
#     for j in range(len(matrix1[0])):
#         row_add.append(matrix1[i][j] + matrix2[i][j])
#     matrix_addition.append(row_add)

# # Subtract the matrices using nested loops
# for i in range(len(matrix1)):
#     row_sub = []
#     for j in range(len(matrix1[0])):
#         row_sub.append(matrix2[i][j] - matrix1[i][j])
#     matrix_subtraction.append(row_sub)

# # Display results
# print("Matrix 1:")
# for row in matrix1:
#     print(row)

# print("Matrix 2:")
# for row in matrix2:
#     print(row)

# print("Matrix Addition Result:")
# for row in matrix_addition:
#     print(row)

# print("Matrix Subtraction Result:")
# for row in matrix_subtraction:
#     print(row)




#find inverse of a matrix
matrix = [[8, 6], [13, 9]]

# calculate the determinant
determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

if determinant == 0:
    print("The matrix is not invertible.")
else:
    inverse = [[matrix[1][1] / determinant, -matrix[0][1] / determinant],[-matrix[1][0] / determinant, matrix[0][0] / determinant]]
    print("Inverse Matrix:")
    for row in inverse:
        print(row)
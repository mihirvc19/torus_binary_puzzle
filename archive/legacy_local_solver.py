#First step is into input a matrix

#Function for printing the puzzle
def printm(matrix):
  for i in matrix:
    for j in i:
      print(j, end=' ')
    print()

#Function for inputting the puzzle as per the user
def inputm(matrix):
  global n
  for i in range(n):
    x = input(f'Enter row {i+1}: ')
    l = []
    for j in x:
      if j != '_':
        j = int(j)
      l.append(j)
    matrix[i] = l

n = int(input('Enter number of columns: '))
matrix = [[0 for x in range(n)] for y in range(n)]
inputm(matrix)

d = {0:1, 1:0}
def checker(y, x):
    global matrix
    #Checking in horizontal
    for i in range(n-2, -2, -1):
      if matrix[y][i] == matrix[y][i+1] and matrix[y][i]!='_':
        matrix[y][i-1] = d[matrix[y][i]]
        checker(y, i)
        printm(matrix)
        if i + 2 == n:
          i = -2
        matrix[y][i+2] = d[matrix[y][i]]
        checker(y, i)
        printm(matrix)
      if matrix[y][i+1]==matrix[y][i-1]and matrix[y][i-1]!='_':
        matrix[y][i] = d[matrix[y][i-1]]
        checker(y, i)
        printm(matrix)

    #Checking in vertical
    for i in range(n-2, -2, -1):
      if matrix[i][x] == matrix[i+1][x] and matrix[i][x]!='_':
        matrix[i-1][x] = d[matrix[i][x]]
        checker(i, x)
        printm(matrix)
        if i + 2 == n:
          i = -2
        matrix[i+2][x] = d[matrix[i][x]]
        checker(i, x)
        printm(matrix)
      if matrix[i+1][x]==matrix[i-1][x]and matrix[i+1][x]!='_':
        matrix[i][x] = d[matrix[i-1][x]]
        checker(i, x)
        printm(matrix)


for i in range(n):
  checker(i, i)

printm(matrix)


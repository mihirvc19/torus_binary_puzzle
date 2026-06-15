import math, itertools
#Function for printing the puzzle
def printm(matrix):
  for i in matrix:
    for j in i:
      print(j, end=' ')
    print()

#Function for inputting the puzzle as per the user
def inputm(matrix):
  global n
  print('Enter in the format, (1,2) - 0')
  while True:
    x = input(f'Enter coordinates - value: ')
    matrix[int(x[1])][int(x[3])] = int(x[-1])
    i = input('Do you want to enter more? y/n')
    if i == 'n':
      break

n = int(input('Enter number of columns: '))
matrix = [['_' for x in range(n)] for y in range(n)]
inputm(matrix)
matrix = [['_','_','_',1,1,'_','_',0], ['_',0,'_','_','_',0,'_','_'], ['_',0,0,'_','_','_','_','_'], [1,'_','_','_','_','_','_','_'], ['_','_','_','_','_','_','_',1], ['_','_',1,'_','_','_','_','_'], [0,'_','_','_','_','_','_','_'], ['_','_','_','_','_','_','_','_']]

d = {0:1, 1:0}
linker = {n:0, n+1:1}
for i in range(n):
  linker[i] = i
  linker[-i] = -i

def checker(i, j):
  global matrix, l

  for inc in [-1, 1]:
    if matrix[i][linker[(inc*2)+j]] == matrix[i][j] and matrix[i][j] != '_' and matrix[i][linker[(inc)+j]] == '_':
      temp = [(i,j), (i, (inc*2)+j)]
      l.append(temp)

    if matrix[linker[(inc*2)+i]][j] == matrix[i][j] and matrix[i][j] != '_' and matrix[linker[(inc)+i]][j] == '_':
      temp = [(i,j), ((inc*2)+i, j)]
      l.append(temp)    
    
    if matrix[i][linker[inc+j]] == matrix[i][j] and matrix[i][j] != '_' and (matrix[i][linker[(inc*2)+j]] == '_' or matrix[i][linker[j-inc]] == '_'):
      temp = [(i,j), (i, inc+j)]
      l.append(temp)

    if matrix[linker[inc+i]][j] == matrix[i][j] and matrix[i][j] != '_' and (matrix[linker[(inc*2)+i]][j] == '_' or matrix[linker[i-inc]][j] == '_'):
      temp = [(i,j), (inc+i, j)]
      l.append(temp)


def filler(pair):
  global matrix, l, n
  summ = int(math.fabs((pair[0][0] - pair[1][0]) + (pair[0][1] - pair[1][1])))
  #print(pair, summ)
  val = d[matrix[pair[0][0]][pair[0][1]]]
  i = (pair[0][0] + pair[1][0]) / 2
  j = (pair[0][1] + pair[1][1]) / 2
  if summ == 2:
    matrix[linker[int(i)]][linker[int(j)]] = val
    checker(linker[int(i)], linker[int(j)])
  elif summ == 1:
    if int(i) != i:
      matrix[linker[int(i+1.5)]][int(j)] = val
      matrix[linker[int(i-1.5)]][int(j)] = val
      checker(linker[int(i+1.5)], int(j))
      checker(linker[int(i-1.5)], int(j))
    elif int(j) != j:
      matrix[int(i)][linker[int(j+1.5)]] = val
      matrix[int(i)][linker[int(j-1.5)]] = val
      checker(int(i), linker[int(j+1.5)])
      checker(int(i), linker[int(j-1.5)])

def TCcheck(l):
    x = l[-1]
    count = 1
    for i in range(n-2, -1, -1):
        if l[i] == x:
            count +=1
        else:
            x = l[i]
            count = 1
        if count > 2:
            return False
    return True


## Local Solver ##

#Part 1: Gathering initial local instances
l = [] 
for i in range(n):
  for j in range(n):
    if matrix[i][j] != '_':
      checker(i,j)

rowcheck = 0
while rowcheck!= 2*n:

  primel=[]
  for iter in l:
    filler(iter)
    # printm(matrix)
    # print('\n\n\n')
  l.clear()
  rowcheck = 0
  for orientation in range(2):
    for pos, row in enumerate(matrix):
      temp = []
      #Obtaining a list of all the elements missing in a row
      if row.count('_'):
        for i in range(n//2 - row.count(0)):
          temp.append(0)
        for i in range(n//2 - row.count(1)):
          temp.append(1)
        #Creating a list of all the permutations of the need elements
        bl = list(itertools.permutations(temp))
        bl = set(bl)
        bl = list(bl)
        fl = []
        #Filling in those needed elements into teh current row and checking conditions
        for permlists in bl:
          tl = row.copy()
          count = 0
          for element in range(n):
            if tl[element] == '_':
              tl[element] = permlists[count]  
              count += 1
          if TCcheck(tl) and tl not in matrix:
            fl.append(tl)
        # print(fl)
        #Now that we have possible lsits, we ujst need to find whichever ones have constatn values in each place
        for i in range(n):
          if row[i] == '_':
            val = 0
            for j in range(len(fl)):
              val+=fl[j][i]
            if val == 0 or val == len(fl):
              if val == 0:
                row[i] = 0
              elif val == len(fl):
                row[i] = 1
              # print(orientation,'\n')
              # printm(matrix)
              # print('\n\n\n')
              if orientation == 0:
                primel.append((pos, i))
              else:
                primel.append((i, pos))
      else:
        rowcheck += 1
  
    for i in range(n):
      for j in range(n):
        if j > i:
          matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
  
  for i in primel:
    checker(i[0], i[1])


printm(matrix)
# print(l)
  


      
       

    
  

  

#Defined Functions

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
      j = int(j)
      l.append(j)
    matrix[i] = l

#Function to check whether a given list satisfies the condition require for a row/column in a TBP
def RCcheck(rc, type):
  global n, gcond, vcount, outer
  if sum(rc[:n]) != n//2: #This checks if there are an equal number of 1s or 0s in a row/column. If not, then immediately return false
    gcond = False
    vcount += 1
    print(f'Violation {vcount}: Unequal numbers of 0s and 1s in {type} {outer+1}')

  #This essentially checks if there are more than 2 consecutive elements next to each other. If yes, then loop breaks and False is returned
  x = rc[0]
  count = 1
  for i in range(1, n+2):
    if rc[i] == x:
      count += 1
    else:
      x = rc[i]
      count = 1
    if count == 3:
      vcount += 1
      print(f'Violation {vcount}: More than 2 consecutive elements next to each other in {type} {outer+1}')
      gcond = False
      return False
  else:
    return True
    
def tbpcheck(matrix):
  global n, gcond, vcount, outer
  vcount = 0
  gcond = True
  lh, lv = [], [] #The purpose of having these lists is to check whether any columns or rows repeat. lh = rows & lv = columns.
  for outer in range(n):
    l1, l2 = [], []
    for inner in range(n-1, -3, -1): #To check whether a row/column satisfies the Torus condition, we need to just check till 2 elements more
      l1.append(matrix[outer][inner]) #l1 makes a list of the rows
      l2.append(matrix[inner][outer]) #l2 makes a list of columns
    if l1 in lh:
      gcond = False
      vcount+=1
      print(f'Violation {vcount}: Row {outer+1} is the same as Row {lh.index(l1)+1}')
    if l2 in lv: #Checking whether lists obtained are repitions of previously checked lists
      gcond = False
      vcount += 1
      print(f'Violation {vcount}: Column {outer+1} is the same as Column {lv.index(l1)}')
    if l1 not in lh and l2 not in lv:
      #Updating lists lh and lv
      lh.append(l1)
      lv.append(l2)
      #Checking whether row or column satisfy the conditions. If either one or both dont qualify then return False
      if RCcheck(l1, 'Row') == False or RCcheck(l2, 'Column') == False:
        gcond = False
  
  return gcond

###Input Samples###

##Correct way of inputting##

# Enter row 1: 101110
# Enter row 2: 010011
# Enter row 3: 100101
# Enter row 4: 011010
# Enter row 5: 001101
# Enter row 6: 110100

##Incorrect ways of inputting##

# Enter row: one zero onezero zero zero one
# Enter row: [0, 1, 1, 0, 1, 0]
# Enter row: 1 0 0 1 0 1

n = int(input('Enter number of columns: '))
matrix = [[0 for x in range(n)] for y in range(n)]
inputm(matrix)
if tbpcheck(matrix) == True:
  print('It is a Torus Binary Puzzle!')
else:
  print('It is not a Torus Binary Puzzle!')
#Plan of action

#Step 1: Load all the possible torus combinations into a list. It's index will be its value. 

n = int(input('Enter the n: '))
starter = [0]*(n//2) + [1]*(n//2)
terminator = [1, 0] * (n//2)
TorusCombos = [terminator]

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

def TorCom(l):
    global terminator, TorusCombos
    swapl = []
    for i in range(len(l)-1, 0, -1):
        if l[i] == 1 and l [i-1] == 0:
            swapl.append(i)
    
    for i in swapl:
        tl = l.copy()
        tl[i], tl[i-1] = tl[i-1], tl[i]
        if tl != terminator:
            if TCcheck(tl) and tl not in TorusCombos:
                TorusCombos.append(tl)
                print(tl)
            TorCom(tl)

'''
def bracelet(l):
    beads = []
    tl = l.copy()
    while tl != l:
        x = l[-1]
        for j in range(-1, -len(l), -1):
            tl[j] = tl[j-1]
        tl[0] = x
        beads.append(tl)

def checker(l, beads):
    status = [0,0,0] #1st is position of permutation, 2nd is flip or not 3rd is flip or not
    tl = l.copy()
    for i in range(4):
        for j in range(len(beads)):
            if tl == 
'''
#Go through list of TorusCombos. If an elements bracelet is not there, create a list and add a bracelet to it. 
    

        



#Step 2: Form bracelets of Torus combinations. Eliminate extra rotations of the same bracelets
#For the sake of investigation, group all the rotations and 

#Step 3: Take n of these torus rows and permutate them in order to form possible TBPs. Each permutations is passed thorugh a column check since rows already satisfy the condition.

#Step 4: If a particular puzzle is valid, then 

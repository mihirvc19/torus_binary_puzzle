
import itertools
x = list(itertools.permutations([1, 0, 0, 1, 1]))
x = set(x)
x = list(x)

print(x)







'''
def permutator(primel, modl, finall):

  for val in range(2):

    if modl.count(val) < primel.count(val) and len(modl) != len(primel):
      modl.append(val)
      permutator()







    if len(modl) != len(primel):
      modl.append(val)
      permutator(primel, modl, finall)

    if modl.count(1) == primel.count(1) and modl.count(0) == primel.count(0) and modl not in finall:
      finall.append(modl)
    
    modl.pop(-1)

primel, modl, finall = [1, 0, 0], [], []

permutator(primel, modl, finall)
print(finall)
'''
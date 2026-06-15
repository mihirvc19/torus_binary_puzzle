n = 6
row = [0,1,'_', 0,1,1]
fl = [[0, 1, 0, 0, 1, 1]]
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

print(row)
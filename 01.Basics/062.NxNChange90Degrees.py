# original 
# 1 2 3
# 4 5 6
# 7 8 9

# Transpose
# 1 4 7
# 2 5 8
# 3 6 9

# Reverse rows 90 deg Clock Wise (final output)
# 7 4 1
# 8 5 2
# 9 6 3 

def rotate_90_CW(mat):
  n = len(mat)

  # transpose
  for i in range(n):
    for j in range(i+1, n):
      mat[i][j], mat[j][i] = mat[j][i], mat[i][j]

  # reverse
  for row in mat:
    row.reverse()

n = int(input("ENter number:"))
mat = [list(map(int,input("Enter numbers:").split())) for i in range(n)]

rotate_90_CW(mat)

for row in mat:
  print(*row) # unwrap the list and gives the matrix

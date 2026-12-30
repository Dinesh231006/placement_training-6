matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]
def wave_print(matrix):
    if not matrix or not matrix[0]:
        return []
    m, n = len(matrix), len(matrix[0])
    out = []

    for j in range(n):
        if j % 2 == 0:
            for i in range(m):
                out.append(matrix[i][j])
        else:
            for i in range(m - 1, -1, -1):
                out.append(matrix[i][j])
    return out
print(wave_print(matrix))
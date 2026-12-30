def symmetric():
    matrix= [
    [1, 2, 3],
    [2, 4, 5],
    [3, 5, 6]
]

    for i in range(len(matrix)):
        for j in range(len(matrix)):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True
print(symmetric())
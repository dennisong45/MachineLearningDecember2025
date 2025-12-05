

print("Test")

firstMatrix =([[1,2],
      [3,4],
    ])
secondMatrix = ([
    [5,6],
    [7,8]
])
'''
    firstRowfirstCol = (A[0][0] * B[0][0]) + (A[0][1] * B[1][0])
    firstRowsecondCol  =(A[0][0] * B[0][1]) + (A[0][1] * B[1][1])
    secondRowfirstCol = (A[1][0] * B[0][0]) + (A[1][1] * B[1][0])
    secondRowsecondCol = (A[1][0] * B[0][1]) + (A[1][1] * B[1][1])

'''

def matrix_calculator(A,B):
    rowALen = len(A)
    rowBLen = len(B)
    colALen = len(A[0])
    colBLen = len(B[0])
    print("Matrix A have ",rowALen , " rows ")
    print("Matrix B have ", rowBLen, " rows ")
    print("Matrix A have ", colALen, " col ")
    print("Matrix B have ", colBLen, " col ")
    # 1 * 5 + 2 * 7
    # Rows of A
    if colALen != rowBLen:
        print("HEY THIS IS IMPOSSIBLE, Column of A must be equal to Row of B")
        return
    ans = [ [0 for _ in range(colBLen)] for _ in range(rowALen)] # M*N * N*P = M*P
    for i in range(rowALen):
        #ColB
        for j in range(colBLen):
            for k in range(colALen):
                ans[i][j] += A[i][k] * B[k][j]
                #Ans[0][0] += A[0][0] * B[0][0]
                #Ans[0][0] += A[0][1] * B[1][0]
                print(ans[i][j])

    # firstRowfirstCol = (A[0][0] * B[0][0]) + (A[0][1] * B[1][0])
    # firstRowsecondCol  =(A[0][0] * B[0][1]) + (A[0][1] * B[1][1])
    # secondRowfirstCol = (A[1][0] * B[0][0]) + (A[1][1] * B[1][0])
    # secondRowsecondCol = (A[1][0] * B[0][1]) + (A[1][1] * B[1][1])
    # print(secondRowsecondCol)
    print(ans)
matrix_calculator(firstMatrix,secondMatrix)

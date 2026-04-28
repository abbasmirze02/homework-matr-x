import random
def create_matrix(n, m):
    A = []
    for i in range(n):
        A += [[0] * m]
        for j in range(m):
            A[i][j] =random.randint(-10, 10)
    return A

N = int(input())
M = int(input())
A = create_matrix(N,M)
for row in A :
    for q in row :
        print(f"{q:4}",end = "")
    print()
    #1
##def maks(A):
##    n = 0
##    while n < N:
##        maks = float('-inf')
##        for i in A[n]:
##            if maks < i:
##                maks = i
##        print(f'{n}ci setir',maks)
##        n += 1
##    m = 0
##    while m < M:
##        mins = float('+inf')
##        for j in range(N):
##            if mins > A[j][m]:
##                mins = A[j][m]
##        print(f'{m}ci sutun',mins)
##        m += 1
##    return 'bitti'
##print(maks(A))
    #2
##def menfi(A):
##    m = 0
##    while m < M:
##        k = 0
##        for i in range(N):
##            if A[i][m] < 0:
##                 k += 1
##        if k != 0:
##            print(k)
##        else:
##            print(m+1,'setir')
##            for j in range(N):
##                print(A[j][m])
##                print( )
##        m += 1
##    return ' '
##print(menfi(A))
# 3
##def deyis(A):
##    for i in range(N):
##        for j in range(M):
##            if A[i][j] % 2 == 0:
##                A[i][j] = A[i][j] // 2
##            else:
##                A[i][j] = (A[i][j])**2
##    return A
##for row in deyis(A) :
##    for q in row :
##        print(f"{q:4}",end = "")
##    print()
#4
##def maks(A):
##  if N >= 2 and M >= 2:  
##    makso = float('-inf')
##    for i in range(N - 1):
##        for j in range(M - 1):
##            k = 0
##            for t in range(j,j + 2):
##             k = A[i][t] + A[i+1][t] + k
##            if makso < k:
##                 makso = k
##    return makso
##  else:
##       return uygundeyil
##print(maks(A))
#5            
##def teze(A):
##     A1 = A
##     for i in range(N):
##        k = 0
##        for j in range(M):
##            if i == 0:
##                if j == 0:
##                 k = A[i][j] + A[i + 1][j] + A[i][j+1]
##                elif j == M-1:
##                    k = A[i][j] + A[i + 1][j] + A[i][j - 1]
##                else:
##                    k = A[i][j] + A[i][j-1] + A[i][j+1] + A[i +1][j]
##            elif i == N-1:
##                if j == 0:
##                 k = A[i][j] + A[i - 1][j] + A[i][j+1]
##                elif j == M-1:
##                    k = A[i][j] + A[i - 1][j] + A[i][j - 1]
##                else:
##                    k = A[i][j] + A[i][j-1] + A[i][j+1] + A[i - 1][j]
##            elif j == 0:
##                k = A[i][j] + A[i - 1][j] + A[i + 1][j] + A[i][j + 1]
##            elif j == M - 1:
##                k = A[i][j] + A[i - 1][j] + A[i + 1][j] + A[i][j - 1]
##            else:
##                k = A[i][j] + A[i][j+1] + A[i][j - 1] + A[i-1][j] + A[i +1][j]
##            A1[i][j] = k
##     return A1
##for row in teze(A) :
##    for q in row :
##        print(f"{q:4}",end = "")
##    print()
#6
##def sira(A):
##   for a in range(N):
##     for i in range(M):
##        for j in range(M - i - 1):
##            if A[a][j] > A[a][j + 1]:
##                A[a][j],A[a][j+1] = A[a][j+1],A[a][j]
##   return A
##
##for row in sira(A) :
##    for q in row :
##        print(f"{q:4}",end = "")
##    print()
#7
##def ac(A):
##    B = []
##    for i in range(N):
##        if i % 2 == 0:
##            for j in range(M):
##                B += [A[i][j]]
##        else:
##            for j in range(M-1,- 1,-1):
##                B += [A[i][j]]
##    return B
##print(ac(A))
#8
##def unikal(A):
##    a = []
##    k = 0
##    c = 0
##    for i in range(N):
##        for j in range(M):
##            q = A[i][j]
##            p = 0
##            for d in range(N):
##                for l in range(M):
##                    if q == A[d][l]:
##                        p += 1
##            if p == 1:
##                a += [q]
##                k += 1
##                c += q
##    return a,k,c
##print(unikal(A))
#9                
##def maks(A):
##    A1 = A
##    n = 0
##    maks = float('+inf')
##    while n < N:
##        cem = 0
##        for i in A[n]:
##            cem += i
##        if maks > cem:
##          maks = cem
##          n1 = n
##        n += 1
##    m = 0
##    mins = float('-inf')
##    while m < M:
##        cem1 = 0
##        for j in range(N):
##            cem1 += A[j][m]
##        if mins < cem1:
##                mins = cem1
##                m1 = m
##        m += 1
##    say = N
##    if M < N:
##        say = M
##    w = 0
##    for z in range(say):
##        A1[n1][z],A1[w][m1] = A1[w][m1],A1[n1][z]
##        w += 1
##    return A1
##print(maks(A))
##for row in maks(A):
##    for q in row :
##        print(f"{q:4}",end = "")
##    print()
#10


























    




















                
    



























    

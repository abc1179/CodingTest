def solution(arr1, arr2):
    ans = [[0]*len(arr2[0]) for _ in range(len(arr1))]
    for i in range(len(arr1)):
        for j in range(len(arr2[0])):
            for k in range(len(arr1[0])):
                ans[i][j] += arr1[i][k] * arr2[k][j]
    
    return ans

#1 4  3 3
#3 2  3 3
#4 1

#2 3 2   5 4 3
#4 2 4   2 4 1
#3 1 4   3 1 1

#2*5 + 3*2 + 2*3 = 10 + 6 + 6
#1*3 + 4*3 = 3 + 12
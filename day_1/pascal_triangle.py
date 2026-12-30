"""You are given an integer numRows.

Return the first numRows of Pascal's triangle.

In Pascal's triangle, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:


 

Example 1:

Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
Example 2:

Input: numRows = 1
Output: [[1]]
 """
 
 class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res=[]
        for i in range(1,numRows+1):
            if i == 1:
                res.append([1])
                continue
            if i == 2:
                res.append([1,1])
                continue
            a=res[-1]
            b=[1,1]
            for j in range(len(a)):
                if j == len(a)-1:
                    res.append(b)
                    break
                c=a[j]+a[j+1]
                b.insert(j+1,c)

        return res
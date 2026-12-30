"""Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

 

Example 1:

Input: strs = ["flower","flow","flight"]
Output: "fl"
Example 2:

Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings."""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs :
            return ""
        if len(strs)==1:
            return strs[0]
        strs=sorted(strs,key=len)
        res=""
        for i in range(len(strs[0])):
            a=strs[0][i]
            b=1
            for j in strs[1::]:
                if j[i] == a:
                    b+=1
                    continue
            if b == len(strs):
                res+=a
            else:
                return res
        if len(res) == 0 or len(res)==len(strs[0]):
            return strs[0]

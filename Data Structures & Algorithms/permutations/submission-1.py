class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        longitud = len(nums)
        res = []
        def backtracking(r: List[int], perm: List[int]):
            if len(perm) == longitud: 
                res.append(perm.copy())
                return 
            for i in range(len(r)):
                curr = r[i]
                perm.append(curr)
                restantes = r[:i] + r[i+1:]
                backtracking(restantes, perm)
                perm.pop()
                
        backtracking(nums, [])
        return res
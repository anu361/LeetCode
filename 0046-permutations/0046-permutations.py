class Solution:
    def __init__(self):
        self.stk_size = 0
        self.nums_l = 0
    
    
    def get_permutations(self, stk, used, nums, permutations):
        if self.stk_size == self.nums_l:
            permutations.append(list(stk))
            return
        
        
        for i in range(self.nums_l):
            if used[i]:
                continue
            
            
            stk.append(nums[i])
            self.stk_size += 1
            used[i] = True
            
            
            self.get_permutations(stk, used, nums, permutations)
            
            
            stk.pop()
            self.stk_size -= 1
            used[i] = False
    
    
    def permute(self, nums: List[int]) -> List[List[int]]:
        stk = []
        permutations = []
        self.nums_l = len(nums)
        used = [False] * self.nums_l
        
        
        self.get_permutations(stk, used, nums, permutations)
        return permutations
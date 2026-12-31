class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_numbers = {} 
        
        for i in range(len(nums)):
            
            current_num = nums[i] 
            
            needed_num = target - current_num
    
            if needed_num in seen_numbers:
                return [seen_numbers[needed_num], i]
            seen_numbers[current_num] = i
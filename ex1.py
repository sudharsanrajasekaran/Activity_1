def two_sum(nums, target):
    num_map = {}
    
    for i in range(len(nums)):
        diff = target - nums[i]
        
        if diff in num_map:
            return [num_map[diff], i]
        
        num_map[nums[i]] = i
print(two_sum([2,7,11,15], 9))

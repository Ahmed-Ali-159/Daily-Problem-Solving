1. Two Sum
----------

---> I have 2 solutions for the problem: first one is the brute force ---> O(n^2) using nested for loops
     and the second one is better ---> I used HashMap ---> O(n)

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # First Solution ---> O(n^2)
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        # Second Solution ---> O(n)
        my_dict = {}
        for i in range(len(nums)):
            wanted = target - nums[i]
            if wanted in my_dict.keys():
                return [i, my_dict[wanted]]
            
            my_dict[nums[i]] = i
        
        # what we do ?!
        	# for each value we store the key which is the number and the value is its index
        	# for each value, before we add it to the dictionary we check if its complement exists or not, if it exists then we return the index of both

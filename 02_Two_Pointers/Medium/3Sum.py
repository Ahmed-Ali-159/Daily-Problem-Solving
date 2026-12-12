15. 3Sum
---------

1) I couldn't solve this problem first, then I took a hint and tried 2 times but every time I fail in some test cases
   and finally I couldn't solve it on my own

2) Here are my trials and the correct solution at the end:

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # First Solution ---> I got a hint from ChatGPT
        # I tried 2 times but I couldn't solve it because I failed in some test cases

        # Here is the Hint:
            # Hint: Think about combining Sorting + Two Pointers.
                # 1. First, consider sorting the array. How would that help you avoid duplicate triplets?
                # 2. Fix one element, then think about how you can use Slow & Fast Pointers (or Left & Right pointers) to find two other elements whose sum equals the negative of the fixed element.
            # Key question: If the sum of your three elements is greater than zero, which pointer should you move? What if it's less than zero?

        # This solution fails in this case:
            # nums = [0,0,0,0]   
                # Output = [[0,0,0],[0,0,0]]    but the expected should be: [[0,0,0]] 

        # nums.sort()        
        # output = []

        # for i in range(len(nums)):
        #     left = i+1
        #     right = len(nums) - 1
        #     while left < right:
        #         if nums[i] + nums[left] + nums[right] == 0:
        #             output.append([nums[i], nums[left], nums[right]])
        #             break
        #         elif nums[i] + nums[left] + nums[right] < 0:
        #             left += 1
        #         else:
        #             right -= 1
        
        # return output

# ----------------------------------------------------------
        
        # Second Trial ---> Wrong too
        # The Problem I couldn't solve:
            # I handled duplicates of the fixed element (nums[i]),
            # but I didn't handle duplicates of nums[left] and nums[right].
            # This caused duplicate triplets to be added to the output.
        
        # nums.sort()        
        # output = []

        # for i in range(len(nums)):
        #     if i > 0:
        #         if nums[i] == nums[i-1]:
        #             continue
        #     left = i+1
        #     right = len(nums) - 1
        #     while left < right:
        #         if nums[i] + nums[left] + nums[right] == 0:
        #             output.append([nums[i], nums[left], nums[right]])
        #             left += 1
        #             right -= 1
        #         elif nums[i] + nums[left] + nums[right] < 0:
        #             left += 1
        #         else:
        #             right -= 1
        
        # return output

# ---------------------------------------------------------------------------

        # Third Trial
        # How this solution fixed the problems of the previous solution:
            # 1. Skip duplicate fixed elements using nums[i] == nums[i-1].
            # 2. After finding a valid triplet, move both pointers.
            # 3. Skip duplicate values at left and right to avoid adding the same triplet more than once.

        nums.sort()
        output = []

        for i in range(len(nums)):

            # Skip duplicate fixed elements
            if i > 0 and nums[i] == nums[i-1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    output.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return output

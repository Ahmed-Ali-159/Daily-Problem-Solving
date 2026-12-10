125. Valid Palindrome
----------------------

1) I solved this problem with 1 solution ---> Two Pointers (left & right)

2) Here is the solution:

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # First Solution ---> Two Pointers
        # Time Complexity: O(n/2) = O(n)
        # Space Complexity: 
        
        # To remove the non-alphanumeric characters ---> isalnum()
        # , and to change from upper case to lower case
        
        new_s = ''.join(c for c in s if c.isalnum()).lower()

        left = 0
        right = len(new_s) - 1
        
        while left <= right:                # exit the loop when the left pointer exceeds the right pointer
            if new_s[left] != new_s[right]:
                return False
            
            left += 1       # Move the left pointer one step forward
            right -= 1      # Move the right pointer one step backward
        
        return True
        

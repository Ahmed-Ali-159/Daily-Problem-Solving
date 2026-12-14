392. Is Subsequence
--------------------

1) I solved this problem with 1 Solution ---> using: Two Pointers (on two Strings & Same Direction)

2) Here is the solution:

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # First Solution ---> Two Pointers (Same Direction)
        # Time Complexity: O(n)
        # Space Complexity: O(1)
        
        # Idea: 
            # Iterate through both strings and match characters while maintaining their relative order. 
            # If characters match, move both pointers; otherwise, move only t_pointer.
        
        ptr_s = 0
        ptr_t = 0

        matched_count = 0
        while ptr_s < len(s) and ptr_t < len(t):
            if s[ptr_s] == t[ptr_t]:
                ptr_s += 1
                ptr_t += 1
                matched_count += 1
            else:
                ptr_t += 1

        # if matched_count == len(s):
        #     return True
        # else:
        #     return False  
        return matched_count == len(s)

        # Note: You could actually eliminate matched_count because ptr_s already represents the number of matched characters.

        

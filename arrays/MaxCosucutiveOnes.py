class Solution:
    def findMaxConsecutiveOnes(self, nums):
        max_streak = 0
        current_streak = 0
        
        # Loop through every number in the list just once
        for num in nums:
            if num == 1:
                # If we see a 1, increase the current streak
                current_streak += 1
            else:
                # If we see a 0, the streak is broken
                # Update the max_streak if the one we just finished is bigger
                if current_streak > max_streak:
                    max_streak = current_streak
                
                # Reset the current streak back to 0
                current_streak = 0
        
        # --- FINAL CHECK ---
        # We need one last check after the loop.
        # Why? If the list ends with 1s (e.g., [1, 0, 1, 1]),
        # the 'else' block never runs for the final streak.
        
        if current_streak > max_streak:
            max_streak = current_streak
            
        return max_streak
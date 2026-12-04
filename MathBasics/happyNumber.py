"""
Question: 202. Happy Number 
Difficulty: Easy 
Topics: Math

Approach: Store each visited value in a set to detect endless cycles, returning True if n reaches 1 or False if a value repeats.

Complexity:
- Time: O(log N)
- Space: O(1)
"""

class Solution():
  def happyNumber(self, num):
    seen = set()

    while num != 1 and num not in seen:
      summation = 0
      seen.add(num)
      while num>0:
        digit = n%10
        summation += digit**2 
        num //= 10
      num = summation 
    return num == 1 

if __name__ == "__main__":
  sol = Solution()
  n = int(input())
  print(sol.happyNumber(n))
  

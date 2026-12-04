"""
Question: 172. Factorial Trailing Zeroes 
Difficulty: Medium
Topics: Math

Approach: since a trailing zeroes appear only when the num is divisible by 2 and 5, we need to count the num of 2s and 5s. as 5s are less in count, we'll go with only counting 5s. 

Complexity:
- Time: 
- Space:
"""

class Solution():
  def factorialTrailingZeroes(self, n: int) -> int:
    if n<5:
      return 0

    zeroes_count = 0
    fives_count = 0

    while fives_count <= n:
      zeroes_count += n//fives_count 
      # something like n/5 + n/25 + n/125 + ..
      fives_count *= 5

    return zeroes_count

if __name__ == "__main__":
  sol = Solution()
  n = int(input())
  print(sol.factorialTrailingZeroes(n))
  

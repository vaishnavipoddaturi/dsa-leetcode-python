"""
Question: 1979. Find GCD of an Array
Difficulty: Easy
Topics: Math, GCD, Euclidean Algorithm, Number Theory

Approach: Find minimum and maximum elements of an array and find their GCD using Euclidean Algorithm.

Complexity:
- Time: O(n + log n)
- Space: O(1)
"""

class Solution():
  def findGCDOfArray(self, nums):
    a, b = max(nums), min(nums)

    while a != 0 and b != 0:
      a, b = b, a % b
    return a

if __name__ == "__main__":
  sol = Solution()
  nums = list(map(int, input().split()))
  print(sol.findGCDOfArray(nums))

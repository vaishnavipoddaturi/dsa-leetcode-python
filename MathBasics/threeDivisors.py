"""
Question: 1952. Three Divisors
Difficulty: 
Topics:

Approach:

Complexity:
- Time: O(sqrt(n))
- Space: O(1)
"""

class Solution():
  def isThree(self, num):
    if num <= 1:
      return False 

    count = 0
    for i in range(1, int(n**0.5)+1):
      if num%i == 0:
        count += 1 
        if n//i != i:
          count += 1 

    return count == 3

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.isThree(num))

"""
Question: 263. Ugly Number
Difficulty: Easy
Topics: Junior, Math

Approach: Write mathematical definition of ugly num, i.e., 2^a * 3^b * 5^c. Now loop a list of the these primes (2, 3, 5), and then use the standard prime factor code, (if num%prime == 0: num //= prime)

Complexity:
- Time: O(log N)
- Space: O(1)
"""

class Solution():
  def isUgly(self, num):
    if n <= 0:
      return False 
      
    for factor in [2, 3, 5]:
      while num % factor == 0:
        num //= factor 

    return num == 1

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.isUgly(num))

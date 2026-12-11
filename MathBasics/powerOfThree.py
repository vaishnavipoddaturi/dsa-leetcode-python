"""
Question: 326. Power of Three
Difficulty: Easy
Topics: Math, Bit Manipulation

Approach: First reject all the negative nums as pows of 3 are strictly positive. Then int divide the num by 3 while num can be divisible by 3. Then return if the num equals 1 because if the num is actually the pow of 3, then it would return 1 and if it's not pow of three, it would return a num greater than 1. make use of Binary thing.

Complexity:
- Time: O(log n)
- Space: O(1)
"""

class Solution():
  def isPowOfThree(self, num):
    if num <= 0:
      return False 

    while num % 3 == 0:
      num //= 3 

    return num == 1

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.isPowOfThree(num))

"""
Question: 231. Power of Two 
Difficulty: Easy
Topics: Math, Bit Manipulation 

Approach: Fisrt, reject all the negative nums as powers of two are strictly positive. Then divide the num with 2 while it remains divisible by 2. Then return if the num equals 1 because if the num is power of two, then it would return 1 and if it's not pow of 2, then it would return num greater than 1. 

Complexity:
- Time: O(log n)
- Space: O(1)
"""

class Solution():
  def isPowOfTwo(self, num):
    if num <= 0:
      return False 

    while num % 2 == 0:
      num //= 2

    return num == 1

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.isPowOfTwo(num))

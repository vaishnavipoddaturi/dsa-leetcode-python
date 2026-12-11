"""
Question: 342. Power Of Four
Difficulty: Easy
Topics: Math, Bit Manipulation

Approach: First, reject all the negative nums as pows of 4 are strictly positve.
          Then, int divide the num with 4 while it can be divided by 4.
          Finally, return if the num equals 1 because if the num is actually the pow of 4, then it'd return 1 else it'd return num greater than 1

Complexity:
- Time: O(log n)
- Space: O(1)
"""

class Solution():
  def isPowOfFour(self, num):
    if num <= 0:
      return False 

    while num % 4 == 0:
      num //= 4 

    return num == 1

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.isPowOfFour(num))

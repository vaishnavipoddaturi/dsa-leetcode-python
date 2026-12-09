"""
Question: 50. Pow(x, n)
Difficulty:
Topics:

Approach:

Complexity:
- Time:
- Space:
"""

class Solution():
  def xPown(self, x, n):
    if n == 0:
      return 1 

    is_negative = n < 0
    if is_negative:
      n = -n 

    result = 1
    while n>0:
      if n%2 == 1:
        result = result * x
        n = n - 1
      else:
        x = x * x
        n = n // 2

    if is_negative:
      return 1.0/result 
    return result 

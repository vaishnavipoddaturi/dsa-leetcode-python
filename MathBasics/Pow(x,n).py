"""
Question: 50. Pow(x, n)
Difficulty: Medium
Topics: Math, Recursion

Approach: Instead of multiplying x by itself n times, keep squaring x and cutting n in half to jump to the answer way faster. Whenever n is odd, multiply the current x into your answer and subtract 1 from n. If n started out negative, do the exact same steps as if it were positive, then flip the final answer (1 / result) at the very end.

Complexity:
- Time: O(log n) 
- Space: O(1) 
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

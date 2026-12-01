"""
Problem: 7. Reverse Integer
Link: https://leetcode.com/problems/reverse-integer/
Difficulty: Medium
Topics: Math

Approach:
- Track the sign separately, extract digits from right to left using modulo 10 and floor division, rebuild the reversed integer, and check 32-bit signed integer bounds before returning.

Complexity:
- Time: O(log10(x)) — runs once per digit
- Space: O(1)
"""

class Solution:
  def reverseInt(self, x):
    rev_num = 0 

    sign = -1 if x<0 else 1
    x = abs(x)

    while x>0:
      last_digit = x%10 
      rev_num = (rev_num*10) + last_digit 
      x //= 10 

    rev_num *= sign 

    if rev_num < (-2**31) or rev_num > (2**31 - 1):
      return 0

    return rev_num 

if __name__ == "__main__":
  sol = Solution()
  print(sol.reverse(123))  # Expected: 321
  print(sol.reverse(-123))  # Expected: -321
  print(sol.reverse(120))  # Expected: 21
  print(sol.reverse(1534236469))  # Expected: 0 (overflow)

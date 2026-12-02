"""
Problem: 9. Palindrome Number
link: https://leetcode.com/problems/palindrome-number/
difficulty: easy
topics: math

Approach: duplicate the given number first in order to check the result later, reverse the original number and check if the dup num and reversed original num are same. 

Complexity:
- Time: 
- Space:
"""

class Solution:
  def isPalindrome(self, num):
    dup = num 

    if num<0:
      return False 
      
    rev_num = 0
    while num>0:
      last_digit = num%10 
      rev_num = (rev_num*10) + last_digit
      num //= 10 

    return rev_num == dup

if name == "__main__":
  n = int(input())

  sol = Solution()
  result = sol.isPalindrome(n)

  print(result)

"""
Question: 1281. Subtract the Products and Sum of Digits of an Integer
Difficulty: Easy
Topics: Math, Mid Level, Weekly Contest 166

Approach: take product and sum of the digits and subtract them 

Complexity:
- Time: O(logN)
- Space: O(1)
"""

class Solution():
  def subtractProductAndSum(self, num):
    product = 1 
    summation = 0

    while num>0:
      last_digit = num%10 
      product *= last_digit 
      summation += last_digit
      num //= 10

    return product - summation 

if __name__ == "__main__":
  sol = Solution()
  n = int(input())
  print(sol.subtractProductAndSum(n))
  

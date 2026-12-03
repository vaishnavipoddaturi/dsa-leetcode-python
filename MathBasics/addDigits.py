"""
Question: 258. Add Digits
Difficulty: Easy
Topics: Math, Simulation, Number Theory

Approach: take a loop that goes till num>0 or summation>0 and take a if condition that checks if num became 0. if 0, then num would be the summation and summation would become 0. 

Complexity: 
- Time: O(log N)
- Space: O(1)
"""

class Solution():
  def addDigits(self, num):
    summation = 0
  
    while num>0 or summation>9:
      if num == 0:
        num = summation
        summation = 0
      last_digit = n%10 
      summation += last_digit 
      num //= 10 
  
    return summation 

if __name__ == "__main__":
  sol = Solution()
  n = int(input())
  print(sol.addDigits(n))
  

"""
Question: 507. Perfect Number 
Difficulty: Easy
Topics: Math, Mid Level

Approach: Find divisors and sum of those divisors and return true if the sum and the num given are equal. 

Complexity:
- Time: O(sqrt(num))
- Space: O(1)
"""

class Solution():
  def perfectNumber(self, num):
    if num <= 1:
      return False 
      
    summation = 0
    for i in range(1, int(num**0.5)+1):
      if num%i == 0:
        summation += i 
        if num//i != i:
          summation += num//i

    return summation == num

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.perfectNumber(num))

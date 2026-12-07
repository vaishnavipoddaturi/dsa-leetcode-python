"""
Question: Finding Prime Factors of n or Prime Factorization (not from leet)
"""

"""
Approach:

Complexity:
- Time: O(sqrt(n) + log n)
- Space: O(1)
"""

class Solution():
  def findingPrimeFactors(self, num):
    factors = []
    for i in range(2, int(n**0.5)+1):
      if num%i == 0:
        factors.append(i)
        while num%i == 0:
          num //= i 

    # after the loop the num gets updated, so sometimes the num that got updated might be a prime and might not get appended
    if num != 1:
      factors.append(num)
    return factors

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.findingPrimeFactors(num))


"""
Approach:

Complexity:
- Time: O(sqrt(n) + log n)
- Space: O(log n)
"""

# Solution 2:
class Solution():
  def findingPrimeFactors(self, num)):
    factors = []
    
    while num%2 == 0:
      factors.append(2)
      num //= 2 
      
    d = 3 
    while d*d <= num:
      while num % d == 0:
        factors.append(d)
        num //= d 
    d += 1 

    if num>2:
      factors.append(num)

    return factors

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sl.findingPrimeFactors(num))

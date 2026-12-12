"""
Question: 204. Count Primes
Difficulty: Medium
Topics: Number Theory, Prime Number Sieve, Math, Sieve Theory, Array

Approach: First generate the list of primes using Sieve of Erastosthenes theorem. Make sure the list only contains bool values. Just return the sum of the list. That returns count of number of True elements in the list.

Complexity:
- Time: x
- Space:
"""

class Solution():
  def countPrimes(self, num):
    if num <= 2:
      return 0 

    is_prime = [True]*n
    is_prime[0] = is_prime[1] = False 
    for i in range(2, int(n**0.5)+1):
      if is_prime[i]:
        for multiple in range(i*i, n, i):
          is_prime[multiple] = False 

    return sum(is_prime)

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.countPrimes(num))

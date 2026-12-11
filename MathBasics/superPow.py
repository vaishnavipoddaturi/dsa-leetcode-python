"""
Question: 372. Super Power
Difficulty: Medium
Topics: Math, Pow(x, n)

Approach: First, make list into an int which is going to be exponent. Then, go with Pow(x, n) method. Finally, return the result mod 1337 since the num is going to be so large.

Complexity:
- Time: O(n + log(expo)) approx O(n**2)
- Space: O(n)
"""

class Solution():
  def supPow(self, a, b):
    expo = 0
    for num in b:
      expo = expo*10 + num

    if expo == 0:
      return 1

    ans = 1
    while expo > 0:
      if expo % 2 == 1:
        ans = (ans * a) % 1337
        expo = expo - 1
      else:
        a = (a * a ) % 1337
        expo = expo // 2

    return ans % 1337

if __name__ == "__main__":
  sol = Solution()
  a = int(input())
  b = list(map(int, input().split()))
  print(sol.supPow(a, b))

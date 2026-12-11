"""
Question: Number to Binary (not from leet)
Difficulty: Easy
Topics: Math, Binary

Approach: Repeatedly extract the least significant bit using num % 2 and append it to a list while integer-dividing num by 2 (num //= 2) until num reaches 0.
          Since remainders are collected from right to left (least to most significant bit), reverse the list and join the characters into the final binary string.

Complexity:
- Time: O(log n)
- Space: O(log n)
"""

class Solution():
  def findBinary(self, num):
    binary_list = []

    while num>0:
      binary_list.append(str(num%2))
      num //= 2

    binary_list.reverse()
    result = "".join(binary_list)
    return result 

if __name__ == "__main__":
  sol = Solution()
  num = int(input())
  print(sol.findBinary(num))

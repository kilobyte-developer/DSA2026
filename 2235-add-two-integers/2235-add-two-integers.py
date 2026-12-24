import math

class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return round(math.log(math.exp(num1) * math.exp(num2)))

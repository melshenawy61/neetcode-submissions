import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = re.sub(r'[\W_]+', '', s).lower()

        return result[::-1]==result
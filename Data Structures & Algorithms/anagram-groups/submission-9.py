from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <=1:
            return [strs]
        groups = defaultdict(list)

        for word in strs:
            count = bytearray(26)

            for char in word:
                count[ord(char) - 97] += 1

            groups[bytes(count)].append(word)

        return list(groups.values())
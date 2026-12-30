class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) > 0:
            z = ""
            n = len(strs)
            for i in range(n):
                s = strs[i]
                if i == n-1:
                    z += s
                else:
                    z += s
                    z += "#+$_-2007_"
            return z
        else:
            return '<EMPTY>'



    def decode(self, s: str) -> List[str]:
        if s is not '<EMPTY>':
            return s.split("#+$_-2007_")
        else:
            return list([])





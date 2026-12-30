class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return ""
        if strs == [""]:
            return "EMPTY"
        return 'JOIN_TEXT'.join(strs)


    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        if s == "EMPTY":
            return [""]
        return s.split("JOIN_TEXT")

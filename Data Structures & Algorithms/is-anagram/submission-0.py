class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        my_dict ={"s":{},"t":{}}
        for i in range(0,len(s)):
            my_dict["s"][s[i]] = my_dict["s"].get(s[i],0)+1
            my_dict["t"][t[i]] = my_dict["t"].get(t[i],0)+1
        
        for i in range(0,len(s)):
            if my_dict["s"][s[i]]!=my_dict["t"].get(s[i],0):
                return False

        return True


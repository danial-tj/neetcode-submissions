class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        myMap = {}
        for i in range(len(s)):
            myMap[s[i]] = myMap.get(s[i],0) +1
            myMap[t[i]] = myMap.get(t[i],0) -1

        
        for key, value in myMap.items():
            if value != 0:
                return False

        return True
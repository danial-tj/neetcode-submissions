class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + '#' + s
        return res


    def decode(self, s: str) -> List[str]:
        counter = ""
        res =[]
        i = 0
        while i < len(s):
            if s[i] == '#':
                length = int(counter)
                res.append(s[i+1 : i +1+ length])
                i = i + 1 + int(counter)
                counter = ""
            
            else:
                counter += s[i]
                i+= 1
        return res
                


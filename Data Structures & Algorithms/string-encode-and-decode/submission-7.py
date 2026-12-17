class Solution:

    def encode(self, strs: List[str]) -> str:
        enc=""
        for i in strs:
            enc+=i+"₹"
        
        return enc 

    def decode(self, s: str) -> List[str]:
        if len(s)==0:
            return []
        com=""
        dec=[]
        for ch in s:
            if ch!="₹":
                com+=ch
            else:
                dec.append(com)
                com=""
        return dec if len(dec)!=0 else [""]
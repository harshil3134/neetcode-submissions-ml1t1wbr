class Solution:

    def encode(self, strs: List[str]) -> str:
        enc=""
        for i in strs:
            enc+=str(len(i))+'#'+i
        print(enc)
        return enc 

    def decode(self, s: str) -> List[str]:
        arr=[]
        if len(s)==0:
            return []
        i=0
        while i<len(s):
            num=""
            while s[i]!='#':
                num+=str(s[i])
                i+=1
            print("num",num,"i",i)
            n=int(num)
            st=""
            while n!=0:
                i+=1
                st+=s[i]
                
                n-=1
            arr.append(st)
            i+=1
        return arr
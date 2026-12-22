class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2)<len(s1):
            return False

        
        dict1={}
        dict2={}
        for ch in s1:
            dict1[ch]=dict1.get(ch,0)+1

        for ch in s2[:len(s1)]:
            dict2[ch]=dict2.get(ch,0)+1
        print(dict2)

        l=0
        r=len(s1)
        if dict1==dict2:
            return True

        while r<len(s2):
            dict2[s2[l]]=dict2.get(s2[l],0)-1
            if dict2[s2[l]]<=0:
                del dict2[s2[l]]
            dict2[s2[r]]=dict2.get(s2[r],0)+1
            l+=1
            r+=1
            # print("dict",dict1, "dict 2",dict2)
            if dict1==dict2:
                return True

        return False





        
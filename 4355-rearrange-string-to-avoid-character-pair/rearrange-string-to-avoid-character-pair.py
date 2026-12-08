class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        r=y*s.count(y)
        s=s.replace(y,"")
        return r+s
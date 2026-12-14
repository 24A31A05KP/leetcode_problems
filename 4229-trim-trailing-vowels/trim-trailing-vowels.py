class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        s1=list(s)
        for i in range(len(s1)-1,-1,-1):
            if s1[i] not in {'a','e','i','o','u'}:
                break
            s1.pop()
        return "".join(s1)
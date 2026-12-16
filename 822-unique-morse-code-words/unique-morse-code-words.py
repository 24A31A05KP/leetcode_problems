class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        morse=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        s=set()
        for i in words:
            t=[]
            for j in i:
                t.append(morse[ord(j)-97])
            s.add("".join(t))
        return len(s)
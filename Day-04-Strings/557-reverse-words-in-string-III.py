class Solution:
    def reverseWords(self, s: str) -> str:
        new_s = []
        s=s.split()

        for i in s:
            i=i[::-1]
            new_s.append(i)

        return " ".join(new_s)
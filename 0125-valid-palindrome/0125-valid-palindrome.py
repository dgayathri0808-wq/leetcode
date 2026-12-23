class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean=""
        for i in s.lower():
            if i.isalnum():
                clean+=i
        if clean==clean[::-1]:
            return True
        else:
            return False
        
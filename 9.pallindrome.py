class Solution(object):
    def isPalindrome(self, x):
        temp = x
        new = 0
        if x < 0:
            return False
        while temp != 0:
            digit = temp % 10
            new = new * 10 + digit
            temp = temp // 10
        if x == new:
            return True
        else:
            return False


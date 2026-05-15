class Solution(object):
    def getLenPalindrome(self, inpt, left, right):
        while left >= 0 and right < len(inpt) and inpt[left] == inpt[right]:
            left -= 1
            right += 1
        return inpt[left+1:right]

    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        longest = 0
        maxStr = ''
        for i in range(len(s)):
            op1 = self.getLenPalindrome(s, i, i)
            op2 = self.getLenPalindrome(s, i, i+1)

            if len(op1) > longest:
                longest = len(op1)
                maxStr = op1

            if len(op2) > longest:
                longest = len(op2)
                maxStr = op2
        return maxStr


sol = Solution()
print(sol.longestPalindrome("[логголавгд"))
print(sol.longestPalindrome("babad"))
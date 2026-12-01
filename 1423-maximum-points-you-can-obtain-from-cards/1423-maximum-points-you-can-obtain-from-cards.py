class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        l = k - 1
        r = len(cardPoints) - 1

        windowsum = sum(cardPoints[:k])
        maxi = windowsum

        for i in range(k):
            windowsum = windowsum - cardPoints[l] + cardPoints[r]
            maxi = max(maxi, windowsum)
            l -= 1
            r -= 1

        return maxi
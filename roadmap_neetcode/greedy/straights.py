#Problem: Given an array of integers representing the values on cards in a hand, determine if it's possible to rearrange them into groups of consecutive numbers of a specified size.
#Solution: Use a frequency count to track how many of each number we have. For each number, try to form a group starting from that number. If we can't form a complete group, return False.

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize != 0:
            return False
        
        count = Counter(hand)
        for num in hand:
            start = num
            while count[start-1]:
                start-=1
            while start <= num:
                while count[start]:
                    for i in range(start, start+groupSize):
                        if not count[i]:
                            return False
                        count[i] -= 1
                start += 1
        return True
            
class Solution:
    from collections import Counter
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counts = Counter(hand)
        hand.sort()
        for card in hand:
            if counts[card] == 0:
                continue
            for i in range(groupSize):
                if counts[card+i]:
                    counts[card+i] -= 1
                else:
                    return False
        return True
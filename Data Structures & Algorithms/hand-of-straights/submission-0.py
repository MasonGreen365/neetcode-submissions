class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counts = Counter(hand)
        hand.sort()
        #for num in hands:
        #   counts[num] = 1+counts.get(num, 0)
        #dont need to store hands so no DS for that
        #case where cant form full groups for length of hand
        if len(hand) % groupSize != 0:
            return False

        for num in hand:
            if counts[num]:
                for i in range(num, num + groupSize):
                    if not counts[i]:
                        return False
                    counts[i] -= 1
        return True
            

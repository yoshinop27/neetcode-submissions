class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        net = [a-b for a,b in zip(gas,cost)]
        res = 0
        total = 0
        for i, station_net in enumerate(net):
            total += station_net
            if total < 0:
                res = i + 1
                total = 0
        return res
        


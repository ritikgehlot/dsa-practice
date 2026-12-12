class Solution:
    def stoneGameVI(self, aliceValues: list[int], bobValues: list[int]) -> int:
        n = len(aliceValues)

        indices = sorted(
            range(n),
            key=lambda i: aliceValues[i] + bobValues[i],
            reverse=True
        )

        alice = bob = 0

        for turn, i in enumerate(indices):
            if turn % 2 == 0:
                alice += aliceValues[i]
            else:
                bob += bobValues[i]

        return (alice > bob) - (alice < bob)
class Solution:
    def findSecretWord(self, words: list[str], master: 'Master') -> None:

        def match(a, b):
            return sum(x == y for x, y in zip(a, b))

        n = len(words)

        scores = [
            [match(a, b) for b in words]
            for a in words
        ]

        candidates = list(range(n))

        while candidates:
            best = -1
            min_worst = float('inf')

            for i in candidates:
                count = [0] * 7

                for j in candidates:
                    count[scores[i][j]] += 1

                worst = max(count[:6])

                if worst < min_worst:
                    min_worst = worst
                    best = i

            result = master.guess(words[best])

            if result == 6:
                return

            candidates = [
                j for j in candidates
                if scores[best][j] == result
            ]
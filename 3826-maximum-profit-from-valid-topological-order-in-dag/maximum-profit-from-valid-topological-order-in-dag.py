class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        order = sorted(range(n), key=score.__getitem__)
        bit = {node: 1 << i for i, node in enumerate(order)}
        parents = [0] * n
        for u, v in edges:
            parents[v] |= bit[u]

        best = [-1] * (1 << n)
        best[0] = 0

        def solve(remaining):
            if best[remaining] != -1:
                return best[remaining]

            position = n - remaining.bit_count() + 1
            choices = remaining
            profit = 0
            while choices:
                current = choices & -choices
                node = order[current.bit_length() - 1]
                if not parents[node] & remaining:
                    value = position * score[node] + solve(remaining ^ current)
                    profit = max(profit, value)
                    if choices == remaining:
                        break
                choices ^= current

            best[remaining] = profit
            return profit

        return solve((1 << n) - 1)
from collections import deque

class Solution:
    def sortItems(
        self,
        n: int,
        m: int,
        group: list[int],
        beforeItems: list[list[int]]
    ) -> list[int]:

        # Give every ungrouped item its own unique group.
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_items = [[] for _ in range(m)]

        for i in range(n):
            group_items[group[i]].append(i)

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build item and group dependency graphs.
        for i in range(n):
            for prev in beforeItems[i]:
                if group[i] == group[prev]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            queue = deque(
                node for node in nodes if indegree[node] == 0
            )
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order

        # Sort groups first.
        group_order = topo_sort(
            group_graph, group_indegree, range(m)
        )

        if len(group_order) != m:
            return []

        result = []

        # Sort items inside each group.
        for g in group_order:
            items = group_items[g]

            item_order = topo_sort(
                item_graph, item_indegree, items
            )

            if len(item_order) != len(items):
                return []

            result.extend(item_order)

        return result
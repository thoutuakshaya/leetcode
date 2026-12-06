
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1

        start = pairs[0][0]

        for node in graph:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        ans = []

        def dfs(node):
            while graph[node]:
                nei = graph[node].pop()
                dfs(nei)
                ans.append([node, nei])

        dfs(start)

        return ans[::-1]

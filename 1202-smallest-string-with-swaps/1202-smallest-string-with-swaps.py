class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by connected component
        groups = {}

        for i in range(len(s)):
            root = find(i)
            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort each group's characters in reverse order
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build smallest string
        ans = []

        for i in range(len(s)):
            root = find(i)
            ans.append(groups[root].pop())

        return "".join(ans)
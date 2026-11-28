
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)

        # Step 1: Count frequency of each factor
        mx = max(f for f, p in items)
        freq = [0] * (mx + 1)

        for f, p in items:
            freq[f] += 1

        # Step 2: Calculate number of divisible item types
        gain = [0] * (mx + 1)

        for f in range(1, mx + 1):
            for j in range(f, mx + 1, f):
                gain[f] += freq[j]

            gain[f] -= 1  # Exclude the item itself

        # Step 3: Sort by price
        items.sort(key=lambda x: x[1])

        min_price = items[0][1]
        ans = 0

        # Step 4: Buy profitable bonus copies
        for f, price in items:

            if price >= 2 * min_price:
                break

            if gain[f] == 0:
                continue

            count = min(gain[f], budget // price)

            ans += count * 2
            budget -= count * price

        # Step 5: Spend remaining budget on cheapest item
        ans += budget // min_price

        return ans


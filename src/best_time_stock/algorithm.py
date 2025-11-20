class Solution:
    """Provides algorithmic solutions to stock trading problems."""

    @staticmethod
    def max_profit(prices: list[int]) -> int:
        """Return the maximum profit achievable from stock trades.

        You are given an array where ``prices[i]`` represents the price of a
        stock on the ``i``-th day. On each day, you may buy and/or sell the
        stock, but you may hold **at most one share** at any time. You may also
        sell and rebuy on the same day as long as you never hold more than one
        share simultaneously.

        This function computes the maximum profit possible under these
        constraints by accumulating all positive day-to-day price differences.

        Args:
            prices: A list of stock prices by day.

        Returns:
            The maximum profit obtainable.

        Example:
            >>> Solution.max_profit([7, 1, 5, 3, 6, 4])
            7
            # Explanation:
            # Buy at 1, sell at 5 (profit 4)
            # Buy at 3, sell at 6 (profit 3)
            # Total = 7
        """
        profit = 0
        for i in range(1, len(prices)):
            diff = prices[i] - prices[i - 1]
            if diff > 0:
                profit += diff
        return profit

from manim import *

from algorithm import Solution


class BestTimeBuySell(Scene):
    """Visualizes the "Best Time to Buy and Sell Stock II" greedy algorithm using Manim.

    This scene animates the process of computing the maximum profit from
    unlimited stock transactions (buy/sell) under the constraint that only
    one share can be held at a time. It illustrates the greedy idea that
    the optimal strategy is to sum all positive price differences between
    consecutive days.

    Features shown in the animation:
        - Input price array visualization
        - Step-by-step cursor scanning of the array
        - Buy/Sell markers with labels
        - Dynamic profit counter using ``Integer``
        - Highlighting profitable vs. non-profitable steps
        - Summary/proof of why the greedy algorithm is optimal

    Attributes:
        DEFAULT_PRICES (list[int]): Default list of stock prices used in
            the example animation.
    """
    DEFAULT_PRICES = [7, 1, 5, 3, 6, 4]

    def construct(self):
        """Builds and animates the greedy stock-trading visualization.

        The method performs the following steps:

        1. Displays the title, subtitle, and example input/output.
        2. Constructs a row of boxes representing daily stock prices,
           along with index labels.
        3. Shows a profit counter that updates whenever a profitable
           transaction is animated.
        4. Iterates through the price list, highlighting each pair of
           consecutive days:
               - If price increases, animates a BUY → SELL transaction
                 and updates total profit.
               - Otherwise, shows a cross mark indicating no trade.
        5. Presents the final computed maximum profit and a brief proof
           explaining the greedy logic.
        6. Cleans up the scene.

        This animation is intended for use in educational videos,
        algorithm explanations, and visualization of greedy strategies.
        """

        prices = self.DEFAULT_PRICES
        profit = Solution.max_profit(prices)

        title = Title("Best Time to Buy and Sell Stock II", match_underline_width_to_text=True)
        subtitle = Text("Unlimited transactions — hold at most one share", font_size=24).next_to(title, DOWN)

        # Example input / output
        example = VGroup(
            Text("Example", weight=BOLD, font_size=30),
            Tex(f"Input: prices = {prices}", font_size=26),
            Tex(f"Output: profit = {profit}", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.85).to_edge(UL)

        self.play(FadeIn(title, shift=UP), Write(subtitle))
        self.wait(0.6)
        self.play(FadeIn(example, shift=LEFT))
        self.wait(0.6)

        # Create array of boxes for prices
        boxes = VGroup()
        box_width = 0.9
        for p in prices:
            rect = Rectangle(width=box_width, height=1.2, stroke_width=2)
            price_txt = Text(str(p), font_size=24)
            cell = VGroup(rect, price_txt).arrange(IN, center=False)
            boxes.add(cell)
        boxes.arrange(RIGHT, buff=0.3).to_edge(DOWN)

        # Index labels
        indices = VGroup(*[Text(str(i), font_size=18) for i in range(len(prices))])
        for idx, cell in enumerate(boxes):
            indices[idx].next_to(cell, DOWN)

        # Profit display (use Integer to animate value changes)
        profit_label = Text("Profit:", font_size=28)
        profit_value = Integer(0, font_size=36)
        profit_display = VGroup(profit_label, profit_value).arrange(RIGHT, buff=0.2).to_corner(UR)

        # Cursor and action markers
        cursor = Arrow(UP, DOWN, buff=0, stroke_width=4, tip_length=0.2).scale(0.6)
        cursor.next_to(boxes[0], UP)

        # Buy/Sell markers as triangles/arrows
        buy_tag = Triangle(fill_opacity=1).scale(0.2).set_color(GREEN)
        sell_tag = Triangle(fill_opacity=1).scale(0.2).set_color(RED).rotate(PI)

        explanation = Text(
            "Greedy: add every positive increase\n(sum of upward steps)",
            font_size=24
        ).to_edge(LEFT).shift(RIGHT * 0.3)

        self.play(FadeIn(boxes), FadeIn(indices), Write(profit_display), FadeIn(explanation))
        self.wait(0.6)

        total_profit = 0

        def animate_transaction(buy_idx, sell_idx, buy_price, sell_price):
            nonlocal total_profit
            moves = []
            buy_m = buy_tag.copy().next_to(boxes[buy_idx], UP, buff=0.15)
            buy_txt = Text(f"BUY\n${buy_price}", font_size=18).next_to(buy_m, UP)
            sell_m = sell_tag.copy().next_to(boxes[sell_idx], UP, buff=0.15)
            sell_txt = Text(f"SELL\n${sell_price}", font_size=18).next_to(sell_m, UP)

            moves.append(FadeIn(buy_m, shift=UP))
            moves.append(FadeIn(buy_txt, shift=UP))
            trade_arrow = Arrow(buy_m.get_bottom(), sell_m.get_bottom(), buff=0.1, stroke_width=3)
            moves.append(GrowFromCenter(trade_arrow))
            moves.append(FadeIn(sell_m, shift=UP))
            moves.append(FadeIn(sell_txt, shift=UP))

            gain = sell_price - buy_price
            total_profit += gain
            moves.append(Indicate(profit_value, scale_factor=1.2))
            moves.append(ApplyMethod(profit_value.set_value, total_profit, run_time=0.6))

            moves.append(FadeOut(buy_m, shift=DOWN, run_time=0.4))
            moves.append(FadeOut(buy_txt, shift=DOWN, run_time=0.4))
            moves.append(FadeOut(trade_arrow, run_time=0.3))
            moves.append(FadeOut(sell_m, shift=DOWN, run_time=0.4))
            moves.append(FadeOut(sell_txt, shift=DOWN, run_time=0.4))

            return moves

        # scanning
        for i in range(1, len(prices)):
            self.play(ApplyMethod(cursor.next_to, boxes[i], UP))
            highlight = SurroundingRectangle(VGroup(boxes[i - 1], boxes[i]), color=YELLOW, buff=0.15)
            self.play(Create(highlight))
            self.wait(0.25)

            if prices[i] > prices[i - 1]:
                tx_anim = animate_transaction(i - 1, i, prices[i - 1], prices[i])
                for a in tx_anim:
                    self.play(a)
                self.wait(0.25)
            else:
                cross = Cross(boxes[i], stroke_width=4).scale(0.35)
                cross.move_to(boxes[i])
                self.play(FadeIn(cross, scale=0.5), run_time=0.4)
                self.wait(0.25)
                self.play(FadeOut(cross))

            self.play(FadeOut(highlight))
            self.wait(0.15)

        final_box = SurroundingRectangle(profit_display, color=GREEN, buff=0.2)
        congrats = Text(f"Maximum profit = {total_profit}", font_size=32).next_to(profit_display, LEFT, buff=0.6)
        self.play(Create(final_box), Write(congrats))
        self.wait(1.5)

        proof = BulletedList(
            "Every upward step contributes its difference",
            "Summing positive differences equals total gain across rises",
            "Greedy transactions are optimal"
        ).scale(0.65).to_edge(LEFT).shift(UP * 0.5)
        self.play(FadeIn(proof, shift=RIGHT))
        self.wait(2)

        self.play(
            FadeOut(
                VGroup(
                    boxes, indices, profit_display, explanation, congrats,
                    final_box, proof, example, title, subtitle
                )
            )
        )
        self.wait(0.5)

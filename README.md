# Best Time to Buy and Sell — Manim Visualiser

A small project that demonstrates the greedy solution for LeetCode 122 (Best Time to Buy and Sell Stock II) with a Manim animation.


## Running Locally

1. **Set up environment and install dependencies**:

   - **Create virtual environment**:

     ```bash
     python -m venv .venv
     ```

   - **Activate virtual environment**:

     - On **Linux/macOS**:
       ```bash
       source .venv/bin/activate
       ```

     - On **Windows**:
       ```bash
       .venv\Scripts\activate
       ```

   - **Install dependencies**:

     ```bash
     pip install -r requirements.txt
     ```

2. Install FFmpeg and LaTeX distribution. Refer https://github.com/3b1b/manim


## Run the animation

From the repo root:

```bash
# low quality preview (fast)
manim -pql src/best_time_stock/animation.py BestTimeBuySell

# higher quality
manim -pqh src/best_time_stock/animation.py BestTimeBuySell
```

`-p` opens the resulting video. `-ql` means quick/low quality render — useful while iterating.

## How to modify the input prices

Edit `src/best_time_stock/animation.py` `DEFAULT_PRICES`.

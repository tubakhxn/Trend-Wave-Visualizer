# Trend Wave Visualizer
<h2> creator/dev:tubakhxn </h2>
Trend Wave Visualizer is a Python application that visualizes stock price trends as animated wave-like curves. It downloads historical stock data, smooths the data, computes momentum, and animates raw, smoothed, and momentum waves on a dark-themed 2D plot.

## Features
- Downloads historical stock price data using yfinance
- Smooths price data with rolling average or Savitzky-Golay filter
- Calculates momentum as a wave
- Animated 2D line graph with:
  - Raw price trend
  - Smoothed trend
  - Momentum wave
- Dark background, smooth lines, grid, labels, and title

## Requirements
- Python 3.8+
- numpy
- pandas
- matplotlib
- yfinance
- scipy

## Installation
1. Clone or download this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the main program:
   ```bash
   python main.py
   ```
2. Enter a stock ticker (e.g., AAPL, MSFT) when prompted.
3. The animation window will open displaying the waves.

## Notes
- The animation opens in a Python window and does not save to file by default.
- You can modify the code to change the stock ticker, date range, or smoothing parameters.

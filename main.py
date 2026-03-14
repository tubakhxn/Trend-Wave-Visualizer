import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import yfinance as yf
from scipy.signal import savgol_filter

plt.style.use('dark_background')

# --- Parameters ---
TICKER = input('Enter stock ticker (e.g., AAPL): ').strip() or 'AAPL'
START_DATE = '2022-01-01'
END_DATE = '2024-01-01'
WINDOW = 20  # Rolling window for smoothing
SG_WINDOW = 21  # Savitzky-Golay window (must be odd)
SG_POLY = 3     # Savitzky-Golay polynomial order

# --- Download Data ---
data = yf.download(TICKER, start=START_DATE, end=END_DATE)
dates = pd.to_datetime(data.index)

if data.empty:
    print('No data found for ticker:', TICKER)
    exit(1)
# Ensure prices is 1D
prices = data['Close'].values
if prices.ndim > 1:
    prices = prices.reshape(-1)

dates = pd.to_datetime(data.index)

# --- Smoothing ---
roll_avg = pd.Series(prices).rolling(WINDOW, min_periods=1).mean().values.squeeze()
sg_smooth = savgol_filter(prices.squeeze(), SG_WINDOW, SG_POLY)

# --- Momentum (1st derivative of smoothed) ---
momentum = np.gradient(sg_smooth)

# --- Animation Setup ---
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_facecolor('#181818')
ax.grid(True, color='#333333', linestyle='--', linewidth=0.5)
ax.set_title(f'{TICKER} Trend Wave Visualizer', fontsize=16, color='w')
ax.set_xlabel('Date', color='w')
ax.set_ylabel('Price / Momentum', color='w')

# Format x-axis with fewer ticks
ax.set_xticks(np.linspace(0, len(dates)-1, 8, dtype=int))
ax.set_xticklabels([dates[i].strftime('%Y-%m-%d') for i in np.linspace(0, len(dates)-1, 8, dtype=int)], rotation=30, color='w')
ax.tick_params(axis='y', colors='w')

raw_line, = ax.plot([], [], color='#1f77b4', lw=2, label='Raw Price')
smooth_line, = ax.plot([], [], color='#ff7f0e', lw=2, label='Smoothed')
momentum_line, = ax.plot([], [], color='#2ca02c', lw=2, label='Momentum')
ax.legend(facecolor='#222', edgecolor='#444', fontsize=12)

# --- Animation Function ---
def animate(i):
    end = i + 1
    raw_line.set_data(np.arange(end), prices[:end])
    smooth_line.set_data(np.arange(end), sg_smooth[:end])
    momentum_line.set_data(np.arange(end), momentum[:end])
    return raw_line, smooth_line, momentum_line

ax.set_xlim(0, len(prices)-1)
all_y = np.concatenate([prices, sg_smooth, momentum])
ax.set_ylim(np.min(all_y)*0.98, np.max(all_y)*1.02)

ani = animation.FuncAnimation(fig, animate, frames=len(prices), interval=30, blit=True, repeat=False)

plt.tight_layout()
plt.show()

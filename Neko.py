import matplotlib.pyplot as plt
import numpy as np
import time

# 24-hour crypto mapping
HOURS_MAP = [
    ("BTC", "Bitcoin"),
    ("ETH", "Ethereum"),
    ("USDT", "Tether"),
    ("BNB", "BNB"),
    ("USDC", "USD Coin"),
    ("ADA", "Cardano"),
    ("SOL", "Solana"),
    ("XRP", "XRP"),
    ("DOGE", "Dogecoin"),
    ("DOT", "Polkadot"),
    ("MATIC", "Polygon"),
    ("LTC", "Litecoin"),
    ("NEK", "Neko"),
    ("LINK", "Chainlink"),
    ("XLM", "Stellar"),
    ("AVAX", "Avalanche"),
    ("TRX", "TRON"),
    ("SHIB", "Shiba Inu"),
    ("NEAR", "NEAR Protocol"),
    ("ATOM", "Cosmos"),
    ("ALGO", "Algorand"),
    ("FTM", "Fantom"),
    ("AAVE", "Aave"),
    ("UNI", "Uniswap"),
]

def draw_crypto_clock():
    now = time.localtime()
    hour = now.tm_hour
    current_time = time.strftime("%H:%M:%S")

    fig, ax = plt.subplots(figsize=(8,8), subplot_kw={"projection": "polar"})
    ax.set_theta_direction(-1)   # clockwise
    ax.set_theta_offset(np.pi/2) # start from top

    # Angles for each of 24 hours
    angles = np.linspace(0, 2*np.pi, 24, endpoint=False)

    # Plot markers for each hour
    for i, (angle, (symbol, name)) in enumerate(zip(angles, HOURS_MAP)):
        ax.text(angle, 1.1, symbol, ha="center", va="center", fontsize=12,
                color="red" if i == hour else "black", fontweight="bold" if i == hour else "normal")
        ax.plot([angle, angle], [0, 1], color="gray", linewidth=0.5, alpha=0.5)

    # Highlight current hour
    ax.scatter([angles[hour]], [1], color="cyan", s=200, zorder=5)

    # Title with current time and crypto
    sym, name = HOURS_MAP[hour]
    ax.set_title(f"Crypto Clock\n{current_time} — Hour {hour}: {sym} ({name})", va="bottom")

    # Clean look
    ax.set_rticks([])
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_frame_on(False)

    plt.show()

if __name__ == "__main__":
    draw_crypto_clock()

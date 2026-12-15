import os

PREDICTION = "BTC $45,500 on Friday 18 Dec: Bitcoin remains weak below $46,000, so staying near the lows looks more likely than a sharp rebound."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(PREDICTION)
print(PREDICTION)

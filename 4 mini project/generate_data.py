
import pandas as pd

data = []

for i in range(1, 61):
    data.append({
        "campaign_id": f"C{i:03}",
        "channel": "Google Ads",
        "start_date": "2026-01-01",
        "spend": 0,
        "impressions": 10000,    
        "clicks": 500,
        "conversions": 50
    })

df = pd.DataFrame(data)

df.to_csv("data/zero_clicks.csv", index=False)

print("60 zero-click test records created successfully!")

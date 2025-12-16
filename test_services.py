# test_services.py

from services import (
    get_trend_by_id,
    explain_trend,
    get_growth_snapshot,
    generate_caption
)
trend = get_trend_by_id(1)
print(trend)

if trend:
    explanation = explain_trend(trend)
    print(explanation)

snapshot = get_growth_snapshot(trend)
print (snapshot)

caption = generate_caption(trend)
print(caption)
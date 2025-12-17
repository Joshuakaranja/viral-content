from data import trends

def discover_trends(trends, platform=None, min_score=None, sort_by="score"):
    results = trends

    if platform:
        results = [t for t in results if t["platform"].lower() == platform.lower()]

    if min_score:
        results = [t for t in results if t["score"] >= min_score]

    if sort_by == "score":
        results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results


def paginate(items, page=1, limit=10):
    start = (page - 1) * limit
    end = start + limit
    return items[start:end]


def get_trend_by_id(trend_id):
    for trend in trends:
        if trend ["id"] == trend_id:
            return trend
        return None

def explain_trend(trend):
    if trend ["score"]>85:
        return "this trend is rapidly growing with high engagement."
    elif trend["score"]:
        return "This trend shows steady growth and goos creator adoption."
    else:
        return"This trend has moderate traction and niche appeal."
    
def get_growth_snapshot (trend):
    base=trend["score"]
    return [base -40, base-25, base-15, base-5 , base]

def generate_caption(trend):
    topic = trend["topic"]
    platform = trend ["platform"]   



    return(
        f"{topic} is trending on {platform}!"
        "Jump on it now before it peaks "
    )

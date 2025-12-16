from data import trends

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
from flask import Flask, jsonify, request
from db import db
from services import discover_trends, paginate
from services import (
    explain_trend,
    get_growth_snapshot,
    generate_caption
)

def create_app():
    app = Flask(__name__)

    #  CONFIG FIRST
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///trends.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    #  INIT EXTENSIONS
    db.init_app(app)

    # IMPORT MODELS ONLY AFTER INIT
    from models import Trend

    @app.route("/trends")
    def trends_discovery():
        platform=request.args.get("platform")
        min_score=request.args.get("min_score",type=int)
        page=request.args.get("page",default=1,type=int)
        limit=request.args.get("limit",default=10,type=int)

        all_trends=Trend.query.all()
        trend_dicts=[t.to_dict()for t in all_trends]

        discovered=discover_trends(
            trend_dicts,
            platform=platform,
            min_score=min_score
        )

        paginated_results = paginate(discovered,page=page,limit=limit)

        return jsonify({
            "page":page,
            "limit":limit,
            "total":len(discovered),
            "results":paginated_results

        })

    @app.route("/trends/<int:trend_id>")
    def trend_detail(trend_id):
        trend = Trend.query.get(trend_id)

        if not trend:
            return jsonify({"error": "Trend not found"}), 404

        trend_dict = trend.to_dict()

        return jsonify({
            "trend": trend_dict,
            "explanation": explain_trend(trend_dict),
            "growth": get_growth_snapshot(trend_dict),
            "caption": generate_caption(trend_dict)
        })

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

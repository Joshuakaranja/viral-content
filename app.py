from flask import Flask, jsonify
from db import db
from services import (
    explain_trend,
    get_growth_snapshot,
    generate_caption
)

def create_app():
    app = Flask(__name__)

    # ✅ CONFIG FIRST
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///trends.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # ✅ INIT EXTENSIONS
    db.init_app(app)

    # ⬇️ IMPORT MODELS ONLY AFTER INIT
    from models import Trend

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

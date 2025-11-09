from flask import Flask, jsonify, request
import utils

app = Flask(__name__)


@app.route("/analyze", methods=["POST"])
def analyze_text():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Missing 'text' field in JSON body"}), 400

    text = data["text"]

    keywords = utils.analyze_keywords(text)
    phones = utils.analyze_phone_numbers(text)
    emails = utils.analyze_email_address(text)
    urls = utils.analyze_urls(text)

    prob, label = utils.predict(text)
    prob_str = f"{prob * 100:.0f}"
    
    conclusion = utils.generate_conclusion(
        scam_probability=prob,
        label=label,
        keyword_analysis=keywords,
        phone_analysis=phones,
        email_analysis=emails,
        url_analysis=urls,
    )

    response_data = {
        "summary": {
            "label": label,
            "probability": prob_str,
            "conclusion_text": conclusion,
        },
        "keywords": keywords if keywords else [],
        "phones": phones,
        "emails": emails,
        "urls": urls,
    }

    try:
        return jsonify(data=response_data)
    except TypeError as e:
        if "not JSON serializable" in str(e):
            import numpy

            def convert_numpy(obj):
                if isinstance(obj, numpy.integer):
                    return int(obj)
                if isinstance(obj, numpy.floating):
                    return float(obj)
                if isinstance(obj, numpy.ndarray):
                    return obj.tolist()
                raise TypeError

            import json

            clean_json = json.dumps(response_data, default=convert_numpy)

            from flask import Response

            return Response(clean_json, mimetype="application/json")
        else:
            return jsonify({"error": f"Internal server error: {e}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=8000)

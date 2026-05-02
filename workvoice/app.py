from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json, os, webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")
REQUIRED_DIMENSIONS = ["diversity", "growth", "wlb", "management", "interview"]

def load_json(filename):
    with open(os.path.join(DATA_DIR, filename), "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(filename, data):
    with open(os.path.join(DATA_DIR, filename), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

COMPANIES = load_json("companies.json")
REVIEWS = load_json("reviews.json")

def avg(values):
    return sum(values) / len(values) if values else 0.0

def round1(value):
    return round(value, 1)

def get_company_reviews(company_id):
    return [review for review in REVIEWS if review["companyId"] == company_id]

def summarize_comment_text(reviews):
    text = " ".join(review.get("comment", "") for review in reviews).lower()
    positives, negatives = [], []
    if "support" in text or "respectful" in text or "mentorship" in text:
        positives.append("supportive environment")
    if "growth" in text or "learned" in text or "exposure" in text:
        positives.append("good growth opportunity")
    if "stable" in text or "structured" in text or "sustainable" in text:
        positives.append("relatively stable environment")
    if "overtime" in text or "pressure" in text or "intense" in text:
        negatives.append("high workload pressure")
    if "chaotic" in text or "changed" in text:
        negatives.append("low process stability")
    if "limited" in text:
        negatives.append("limited management support")
    if not positives:
        positives.append("mixed positive feedback")
    if not negatives:
        negatives.append("no dominant concern")
    return positives[:2], negatives[:2]

def get_dimension_scores(reviews):
    return {dim: round1(avg([review[dim] for review in reviews])) for dim in REQUIRED_DIMENSIONS}

def quick_tags_from_scores(scores):
    tags = []
    if scores["growth"] >= 4.0:
        tags.append("High growth")
    if scores["wlb"] <= 2.5:
        tags.append("Heavy workload")
    if scores["wlb"] >= 3.8:
        tags.append("Balanced")
    if scores["management"] >= 3.8:
        tags.append("Strong management")
    if scores["interview"] >= 3.8:
        tags.append("Interview-friendly")
    if scores["diversity"] >= 3.6:
        tags.append("Inclusive feel")
    return tags[:4] or ["Mixed profile"]

def build_company_summary(company, reviews):
    scores = get_dimension_scores(reviews)
    strongest = max(scores.items(), key=lambda item: item[1])
    weakest = min(scores.items(), key=lambda item: item[1])
    label_map = {"diversity":"diversity and inclusion","growth":"growth potential","wlb":"work-life balance","management":"management style","interview":"interview experience"}
    positives, negatives = summarize_comment_text(reviews)
    return {
        "overall": round1(avg(list(scores.values()))),
        "scores": scores,
        "strongest_dimension": label_map[strongest[0]],
        "weakest_dimension": label_map[weakest[0]],
        "highlights": positives,
        "concerns": negatives,
        "quick_tags": quick_tags_from_scores(scores),
        "summary": f"{company['name']} performs best on {label_map[strongest[0]]} ({strongest[1]}/5) and is relatively weaker on {label_map[weakest[0]]} ({weakest[1]}/5).",
    }

def build_company_payload(company):
    reviews = get_company_reviews(company["id"])
    summary = build_company_summary(company, reviews) if reviews else {
        "overall":0.0,"scores":{dim:0.0 for dim in REQUIRED_DIMENSIONS},
        "strongest_dimension":"N/A","weakest_dimension":"N/A","highlights":[],"concerns":[],
        "quick_tags":["No reviews"],"summary":"No reviews yet."
    }
    return {
        "id": company["id"], "name": company["name"], "industry": company["industry"], "city": company["city"],
        "review_count": len(reviews), "overall": summary["overall"], "scores": summary["scores"],
        "strongest_dimension": summary["strongest_dimension"], "weakest_dimension": summary["weakest_dimension"],
        "highlights": summary["highlights"], "concerns": summary["concerns"], "quick_tags": summary["quick_tags"],
        "summary": summary["summary"], "reviews": reviews,
    }

def all_company_payloads(sort_by="overall"):
    payloads = [build_company_payload(company) for company in COMPANIES]
    if sort_by == "overall":
        payloads.sort(key=lambda item: item["overall"], reverse=True)
    elif sort_by in REQUIRED_DIMENSIONS:
        payloads.sort(key=lambda item: item["scores"][sort_by], reverse=True)
    else:
        payloads.sort(key=lambda item: item["overall"], reverse=True)
    return payloads

def compare_companies(company_a_id, company_b_id):
    payloads = {item["id"]: item for item in [build_company_payload(company) for company in COMPANIES]}
    company_a = payloads.get(company_a_id)
    company_b = payloads.get(company_b_id)
    if not company_a or not company_b:
        return None
    return {"company_a": company_a, "company_b": company_b}

def options_payload():
    return {"companies": [{"id": company["id"], "name": company["name"]} for company in COMPANIES], "review_count": len(REVIEWS), "company_count": len(COMPANIES)}

class Handler(BaseHTTPRequestHandler):
    def send_text(self, text, content_type="text/html; charset=utf-8", status=200):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, payload, status=200):
        self.send_text(json.dumps(payload), "application/json; charset=utf-8", status)

    def send_file(self, path, content_type):
        if not os.path.exists(path):
            self.send_error(404, "File not found")
            return
        with open(path, "rb") as f:
            body = f.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path == "/":
            with open(os.path.join(TEMPLATES_DIR, "index.html"), "r", encoding="utf-8") as f:
                return self.send_text(f.read())
        if path == "/static/style.css":
            return self.send_file(os.path.join(STATIC_DIR, "style.css"), "text/css; charset=utf-8")
        if path == "/static/app.js":
            return self.send_file(os.path.join(STATIC_DIR, "app.js"), "application/javascript; charset=utf-8")
        if path == "/api/options":
            return self.send_json(options_payload())
        if path == "/api/companies":
            qs = parse_qs(parsed.query)
            sort_by = qs.get("sort_by", ["overall"])[0]
            return self.send_json({"results": all_company_payloads(sort_by=sort_by)})
        # ==========================
        # Chart API with period & trend
        # ==========================
        if path.startswith("/api/company/chart/"):
            from datetime import datetime, timedelta
            import json
            company_id = path.split("/")[4]
            qs = parse_qs(parsed.query)
            period = qs.get("period", ["3m"])[0]

            now = datetime.now()
            if period == "3m":
                start = now - timedelta(days=90)
                period_str = "Last 3 months"
            elif period == "6m":
                start = now - timedelta(days=180)
                period_str = "Last 6 months"
            else:
                start = now - timedelta(days=365)
                period_str = "All year"

            reviews = [r for r in REVIEWS if str(r["companyId"]) == str(company_id)]
            filtered = []
            for r in reviews:
                try:
                    ct = datetime.fromisoformat(r.get("create_time", now.isoformat()))
                except:
                    ct = now
                if ct >= start:
                    filtered.append(r)

            dims = [
                {"key": "diversity", "name": "Diversity"},
                {"key": "growth", "name": "Growth"},
                {"key": "wlb", "name": "Work-life balance"},
                {"key": "management", "name": "Management"},
                {"key": "interview", "name": "Interview"},
            ]

            chartData = []
            best_dim = "No data"
            best_score = 0

            for d in dims:
                scores = []
                for r in filtered:
                    v = r.get(d["key"])
                    if v is not None:
                        scores.append(float(v))
                cnt = len(scores)
                avg = round(sum(scores)/cnt, 1) if cnt else 0.0
                sorted_scores = sorted(scores)
                mid = round(sorted_scores[len(sorted_scores)//2], 1) if cnt else 0.0
                chartData.append({"name": d["name"], "avg": avg, "mid": mid, "count": cnt})
                if avg > best_score:
                    best_score = avg
                    best_dim = d["name"]

            company = next((c for c in COMPANIES if str(c["id"]) == str(company_id)), {"name": "Company"})
            trend = f"{company['name']} • {period_str} • Best: {best_dim} ({best_score}/5)"

            return self.send_json({
                "chartData": chartData,
                "trend": trend
            })


        if path == "/api/compare":
            qs = parse_qs(parsed.query)
            company_a = qs.get("company_a", [""])[0]
            company_b = qs.get("company_b", [""])[0]
            comparison = compare_companies(company_a, company_b)
            if comparison is None:
                return self.send_json({"error": "Two valid companies are required."}, status=400)
            return self.send_json(comparison)
        self.send_error(404, "Not found")

    def do_POST(self):
        if self.path != "/api/reviews":
            self.send_error(404, "Not found")
            return
        try:
            payload = self.read_json_body()
            company_id = payload.get("companyId", "").strip()
            reviewer = payload.get("reviewer", "").strip() or "Anonymous user"
            comment = payload.get("comment", "").strip()
            if not company_id or not comment:
                return self.send_json({"error": "Company and comment are required."}, status=400)
            new_review = {
                "companyId": company_id, "reviewer": reviewer, "comment": comment,
                "diversity": float(payload.get("diversity", 0)), "growth": float(payload.get("growth", 0)),
                "wlb": float(payload.get("wlb", 0)), "management": float(payload.get("management", 0)),
                "interview": float(payload.get("interview", 0)),
            }
            for dim in REQUIRED_DIMENSIONS:
                if new_review[dim] < 0 or new_review[dim] > 5:
                    return self.send_json({"error": f"{dim} must be between 0 and 5."}, status=400)
            REVIEWS.append(new_review)
            save_json("reviews.json", REVIEWS)
            return self.send_json({"message": "Review submitted successfully."})
        except Exception as e:
            return self.send_json({"error": f"Failed to submit review: {e}"}, status=400)

def main():
    port = 8000
    url = f"http://127.0.0.1:{port}"
    server = HTTPServer(("127.0.0.1", port), Handler)
    print(f"WorkVoice server running at {url}")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    server.serve_forever()

if __name__ == "__main__":
    main()

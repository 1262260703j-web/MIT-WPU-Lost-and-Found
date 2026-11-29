from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "items.json")
CATEGORIES = ["ID Card", "Wallet", "Phone", "Laptop", "Earphones", "Charger",
              "Keys", "Bag", "Bottle", "Books", "Calculator", "Other"]
LOCATIONS = ["Main Gate", "Library", "Cafeteria", "Classroom", "Computer Lab",
             "Auditorium", "Sports Ground", "Hostel", "Parking", "Bus Stop", "Other"]


def load_items():
    """Read saved reports from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_items(items):
    """Save all reports to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(items, file, indent=4)


def find_matches(new_item, items):
    """Compare a new report with open reports of the opposite type."""
    matches = []
    for item in items:
        if item["type"] == new_item["type"] or item["status"] != "open":
            continue

        score = 0
        if item["category"] == new_item["category"]:
            score += 2
        if item["color"].lower() == new_item["color"].lower():
            score += 1
        if item["location"] == new_item["location"]:
            score += 1

        # Compare important words in the descriptions and item names.
        words1 = set((item["name"] + " " + item["description"]).lower().split())
        words2 = set((new_item["name"] + " " + new_item["description"]).lower().split())
        common_words = words1.intersection(words2)
        score += len([word for word in common_words if len(word) > 3])

        if score >= 3:
            matches.append(item["id"])
    return matches


@app.route("/")
def home():
    items = load_items()
    search_text = request.args.get("search", "").lower()
    filter_type = request.args.get("filter", "all")

    visible_items = []
    for item in items:
        if item["status"] == "returned" and filter_type != "returned":
            continue
        if filter_type in ["lost", "found"] and item["type"] != filter_type:
            continue
        if filter_type == "returned" and item["status"] != "returned":
            continue

        searchable = (item["name"] + " " + item["category"] + " " +
                      item["color"] + " " + item["location"] + " " +
                      item["description"]).lower()
        if search_text in searchable:
            visible_items.append(item)

    visible_items.reverse()
    return render_template("index.html", items=visible_items, search=search_text,
                         filter_type=filter_type, all_items=items)


@app.route("/report/<item_type>", methods=["GET", "POST"])
def report(item_type):
    if item_type not in ["lost", "found"]:
        return redirect(url_for("home"))

    if request.method == "POST":
        items = load_items()
        new_item = {
            "id": int(datetime.now().timestamp() * 1000000),
            "type": item_type,
            "name": request.form["name"].strip(),
            "category": request.form["category"],
            "color": request.form["color"].strip(),
            "description": request.form["description"].strip(),
            "location": request.form["location"],
            "date": request.form["date"],
            "contact": request.form["contact"].strip(),
            "status": "open",
            "matches": []
        }

        new_item["matches"] = find_matches(new_item, items)
        for old_item in items:
            if old_item["id"] in new_item["matches"]:
                old_item.setdefault("matches", []).append(new_item["id"])

        items.append(new_item)
        save_items(items)
        return redirect(url_for("home"))

    return render_template("report.html", item_type=item_type,
                         categories=CATEGORIES, locations=LOCATIONS)


@app.route("/returned/<int:item_id>", methods=["POST"])
def mark_returned(item_id):
    items = load_items()
    for item in items:
        if item["id"] == item_id:
            item["status"] = "returned"
            break
    save_items(items)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=False)
    

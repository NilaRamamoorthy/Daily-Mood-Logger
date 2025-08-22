from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory storage for mood logs
mood_logs = []

@app.route("/log-mood", methods=["GET"])
def log_mood_form():
    return render_template("log_mood.html")

@app.route("/mood-result", methods=["POST"])
def mood_result():
    name = request.form.get("name")
    mood = request.form.get("mood")
    reason = request.form.get("reason")

    if not name or not mood or not reason:
        return "All fields are required", 400

    # Save the mood log
    mood_logs.append({
        "name": name,
        "mood": mood,
        "reason": reason
    })

    # Redirect to dynamic thank-you page
    return redirect(url_for("thank_you", name=name))

@app.route("/thank-you/<name>")
def thank_you(name):
    # Get last mood entry for this user
    last_entry = next((m for m in reversed(mood_logs) if m["name"] == name), None)
    if not last_entry:
        return f"No mood entry found for {name}", 404
    return render_template("thank_you.html", entry=last_entry)

@app.route("/logs")
def logs():
    mood_filter = request.args.get("mood")
    if mood_filter:
        filtered = [m for m in mood_logs if m["mood"].lower() == mood_filter.lower()]
    else:
        filtered = mood_logs
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=False)

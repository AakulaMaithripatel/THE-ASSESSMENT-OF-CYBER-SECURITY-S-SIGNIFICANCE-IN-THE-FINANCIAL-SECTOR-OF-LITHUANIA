from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection, initialize_database
from risk_assessment import calculate_risk

app = Flask(__name__)
app.secret_key = "change-this-development-key"


@app.route("/")
def dashboard():
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM risks ORDER BY created_at DESC")
    risks = cur.fetchall()
    cur.execute("SELECT * FROM threats ORDER BY created_at DESC LIMIT 8")
    threats = cur.fetchall()
    cur.execute("SELECT COUNT(*) AS total FROM risks")
    total_risks = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM risks WHERE risk_level='High'")
    high_risks = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM threats WHERE status='Open'")
    open_threats = cur.fetchone()["total"]
    cur.close()
    con.close()
    return render_template(
        "dashboard.html", risks=risks, threats=threats,
        total_risks=total_risks, high_risks=high_risks,
        open_threats=open_threats
    )


@app.route("/risks", methods=["GET", "POST"])
def risks_page():
    if request.method == "POST":
        title = request.form["title"].strip()
        asset = request.form["asset"].strip()
        threat_type = request.form["threat_type"]
        likelihood = int(request.form["likelihood"])
        impact = int(request.form["impact"])
        score, level = calculate_risk(likelihood, impact)

        con = get_connection()
        cur = con.cursor()
        cur.execute(
            """INSERT INTO risks
               (title, asset, threat_type, likelihood, impact, risk_score, risk_level)
               VALUES (%s,%s,%s,%s,%s,%s,%s)""",
            (title, asset, threat_type, likelihood, impact, score, level)
        )
        con.commit()
        cur.close()
        con.close()
        flash("Risk assessment saved.")
        return redirect(url_for("risks_page"))

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM risks ORDER BY created_at DESC")
    risks = cur.fetchall()
    cur.close()
    con.close()
    return render_template("risks.html", risks=risks)


@app.route("/threats", methods=["GET", "POST"])
def threats_page():
    if request.method == "POST":
        title = request.form["title"].strip()
        source = request.form["source"].strip()
        description = request.form["description"].strip()
        severity = request.form["severity"]
        con = get_connection()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO threats (title, source, description, severity) VALUES (%s,%s,%s,%s)",
            (title, source, description, severity)
        )
        con.commit()
        cur.close()
        con.close()
        flash("Threat record added.")
        return redirect(url_for("threats_page"))

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM threats ORDER BY created_at DESC")
    threats = cur.fetchall()
    cur.close()
    con.close()
    return render_template("threats.html", threats=threats)


@app.route("/threats/close/<int:threat_id>", methods=["POST"])
def close_threat(threat_id):
    con = get_connection()
    cur = con.cursor()
    cur.execute("UPDATE threats SET status='Closed' WHERE id=%s", (threat_id,))
    con.commit()
    cur.close()
    con.close()
    flash("Threat marked as closed.")
    return redirect(url_for("threats_page"))


@app.route("/training", methods=["GET", "POST"])
def training_page():
    if request.method == "POST":
        employee = request.form["employee"].strip()
        topic = request.form["topic"].strip()
        status = request.form["status"]
        con = get_connection()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO training (employee, topic, status) VALUES (%s,%s,%s)",
            (employee, topic, status)
        )
        con.commit()
        cur.close()
        con.close()
        flash("Training record saved.")
        return redirect(url_for("training_page"))

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM training ORDER BY created_at DESC")
    records = cur.fetchall()
    cur.close()
    con.close()
    return render_template("training.html", records=records)


@app.route("/compliance", methods=["GET", "POST"])
def compliance_page():
    if request.method == "POST":
        control_name = request.form["control_name"].strip()
        standard = request.form["standard"].strip()
        status = request.form["status"]
        notes = request.form["notes"].strip()
        con = get_connection()
        cur = con.cursor()
        cur.execute(
            """INSERT INTO compliance (control_name, standard_name, status, notes)
               VALUES (%s,%s,%s,%s)""",
            (control_name, standard, status, notes)
        )
        con.commit()
        cur.close()
        con.close()
        flash("Compliance record saved.")
        return redirect(url_for("compliance_page"))

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM compliance ORDER BY created_at DESC")
    records = cur.fetchall()
    cur.close()
    con.close()
    return render_template("compliance.html", records=records)


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)

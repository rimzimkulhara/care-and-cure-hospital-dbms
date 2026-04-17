from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("care_cure.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    age = request.form["age"]
    gender = request.form["gender"]
    disease = request.form["disease"]
    contact = request.form["contact"]

    conn = get_db()
    cursor = conn.cursor()

    # insert patient
    cursor.execute(
        "INSERT INTO patients (name,age,gender,disease,contact) VALUES (?,?,?,?,?)",
        (name, age, gender, disease, contact)
    )
    conn.commit()

    # find specialization
    cursor.execute(
        "SELECT specialization FROM disease_specialization WHERE disease=?",
        (disease,)
    )
    spec = cursor.fetchone()

    doctor_name = "Not Found"
    bed_info = "Not Available"

    if spec:
        cursor.execute(
            "SELECT doctor_id,name FROM doctors WHERE specialization=? LIMIT 1",
            (spec[0],)
        )
        doctor = cursor.fetchone()

        if doctor:
            doctor_name = doctor[1]

            cursor.execute(
                "SELECT bed_id,ward FROM beds WHERE status='Available' LIMIT 1"
            )
            bed = cursor.fetchone()

            if bed:
                bed_info = f"{bed[1]} Bed {bed[0]}"

                cursor.execute(
                    "UPDATE beds SET status='Occupied' WHERE bed_id=?",
                    (bed[0],)
                )
                conn.commit()

    conn.close()

    return render_template("result.html", doctor=doctor_name, bed=bed_info)

if __name__ == "__main__":
    app.run(debug=True)

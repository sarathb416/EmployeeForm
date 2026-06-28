from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

JSON_FILE = "employees.json"


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/employees")
def employees():
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r") as file:
            try:
                data = json.load(file)
            except:
                data = []
    else:
        data = []

    # Try to render the template; if the template loader returns empty for
    # some environments, fall back to a simple HTML table generated here.
    try:
        rendered = render_template("employees.html", employees=data)
        if rendered and rendered.strip():
            return rendered
    except Exception:
        pass

    # Fallback HTML
    rows = []
    for e in data:
        rows.append(
            f"<tr>\n"
            f"<td>{e.get('Employee ID','')}</td>\n"
            f"<td>{e.get('Name','')}</td>\n"
            f"<td>{e.get('Department','')}</td>\n"
            f"<td>{e.get('Designation','')}</td>\n"
            f"<td>{e.get('Salary','')}</td>\n"
            f"<td>{e.get('Email','')}</td>\n"
            f"</tr>"
        )

    table = """
    <!DOCTYPE html>
    <html>
    <head><title>Employees</title></head>
    <body>
    <h2>Saved Employees</h2>
    <table border="1" cellpadding="6">
    <thead><tr><th>Employee ID</th><th>Name</th><th>Department</th><th>Designation</th><th>Salary</th><th>Email</th></tr></thead>
    <tbody>""" + "".join(rows) + """
    </tbody></table>
    <p><a href='/'>Add another</a></p>
    </body></html>
    """

    return table

@app.route("/save", methods=["POST"])
def save_employee():

    employee = {
        "Employee ID": request.form["emp_id"],
        "Name": request.form["name"],
        "Department": request.form["department"],
        "Designation": request.form["designation"],
        "Salary": request.form["salary"],
        "Email": request.form["email"]
    }

    # Load existing employees
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r") as file:
            try:
                employees = json.load(file)
            except:
                employees = []
    else:
        employees = []

    employees.append(employee)

    with open(JSON_FILE, "w") as file:
        json.dump(employees, file, indent=4)

    return render_template("employees.html", employees=employees)

    return "<h3>Employee saved successfully!</h3><a href='/'>Add Another</a>"


if __name__ == "__main__":
    app.run(debug=True)
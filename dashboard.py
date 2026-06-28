from flask import Flask, render_template
import sqlite3

app = Flask(__name__)


@app.route("/")
def home():
    connection = sqlite3.connect("monitor.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, hostname, cpu, ram, disk
        FROM system_metrics
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()
    print(row)
    connection.close()

    # Handle case when database is empty
    if row is None:
        return "No data available in database."

    cpu = row[2]
    ram = row[3]
    disk = row[4]

    def get_status(value):
        if value <= 60:
            return "Healthy", "green"
        elif value <= 80:
            return "Warning", "orange"
        else:
            return "Critical", "red"

    cpu_status, cpu_color = get_status(cpu)
    ram_status, ram_color = get_status(ram)
    disk_status, disk_color = get_status(disk)

    statuses = [cpu_status, ram_status, disk_status]

    if "Critical" in statuses:
        overall_status = "Critical"
        overall_color = "red"
    elif "Warning" in statuses:
        overall_status = "Warning"
        overall_color = "orange"
    else:
        overall_status = "Healthy"
        overall_color = "green"

    return render_template(
        "index.html",
        data=row,
        cpu_status=cpu_status,
        cpu_color=cpu_color,
        ram_status=ram_status,
        ram_color=ram_color,
        disk_status=disk_status,
        disk_color=disk_color,
        overall_status=overall_status,
        overall_color=overall_color
    )


if __name__ == "__main__":
    app.run(debug=True)

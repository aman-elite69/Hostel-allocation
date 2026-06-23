# app.py
# Main Flask application — all routes and greedy algorithm here

from flask import Flask, render_template, request, redirect, url_for
from db import get_connection

app = Flask(__name__)

# ─────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


# ─────────────────────────────────────────
# STUDENT: Register
# ─────────────────────────────────────────
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""

    if request.method == "POST":
        # Get form data
        name       = request.form["name"]
        roll_no    = request.form["roll_no"]
        year       = int(request.form["year"])
        preference = request.form["preference"]  # 'AC' or 'Non-AC'

        conn   = get_connection()
        cursor = conn.cursor()

        try:
            # Insert student into DB with status = 'pending'
            cursor.execute("""
                INSERT INTO students (name, roll_no, year, preference, status)
                VALUES (%s, %s, %s, %s, 'pending')
            """, (name, roll_no, year, preference))

            conn.commit()
            message = "✅ Registered successfully! Wait for admin to run allocation."

        except Exception as e:
            # Roll number already exists
            message = f"❌ Error: {str(e)}"

        finally:
            cursor.close()
            conn.close()

    return render_template("student_register.html", message=message)


# ─────────────────────────────────────────
# ADMIN: Dashboard
# ─────────────────────────────────────────
@app.route("/admin")
def admin():
    conn   = get_connection()
    cursor = conn.cursor(dictionary=True)  # returns rows as dicts

    # Fetch all rooms
    cursor.execute("SELECT * FROM rooms")
    rooms = cursor.fetchall()

    # Fetch all students
    cursor.execute("SELECT * FROM students ORDER BY year DESC")
    students = cursor.fetchall()

    # Fetch allocations with student and room info
    cursor.execute("""
        SELECT s.name, s.roll_no, s.year, s.preference,
               r.room_no, r.room_type, a.allocated_at
        FROM allocations a
        JOIN students s ON a.student_id = s.id
        JOIN rooms    r ON a.room_id    = r.id
        ORDER BY a.allocated_at DESC
    """)
    allocations = cursor.fetchall()

    # Fetch waiting list
    cursor.execute("SELECT * FROM students WHERE status = 'waiting'")
    waiting = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin.html",
                           rooms=rooms,
                           students=students,
                           allocations=allocations,
                           waiting=waiting)


# ─────────────────────────────────────────
# ADMIN: Add Room
# ─────────────────────────────────────────
@app.route("/add_room", methods=["POST"])
def add_room():
    room_no   = request.form["room_no"]
    room_type = request.form["room_type"]   # 'AC' or 'Non-AC'
    capacity  = int(request.form["capacity"])

    conn   = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO rooms (room_no, room_type, capacity, occupied)
            VALUES (%s, %s, %s, 0)
        """, (room_no, room_type, capacity))
        conn.commit()

    except Exception as e:
        print("Add room error:", e)

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("admin"))


# ─────────────────────────────────────────
# GREEDY ALGORITHM — Core Logic
# ─────────────────────────────────────────
def run_greedy_allocation():
    """
    GREEDY ALGORITHM STEPS:
    1. Fetch all pending students
    2. Sort by year DESC (senior = higher priority)
    3. For each student:
       a. Find rooms matching their preference
       b. Filter only rooms with free space
       c. Pick the FIRST available room (greedy choice)
       d. Update room occupied count
       e. Insert into allocations table
       f. If no room found → mark as 'waiting'
    
    Time Complexity: O(n log n) for sorting
                     O(n * m) for allocation loop
                     n = students, m = rooms
    """

    conn   = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Step 1: Get all pending students
    cursor.execute("""
        SELECT * FROM students
        WHERE status = 'pending'
        ORDER BY year DESC   -- Senior students get priority (greedy)
    """)
    pending_students = cursor.fetchall()

    for student in pending_students:

        # Step 2: Find a matching available room
        cursor.execute("""
            SELECT * FROM rooms
            WHERE room_type = %s
              AND occupied < capacity
            LIMIT 1
        """, (student["preference"],))
        # LIMIT 1 = greedy choice — take the first available room

        room = cursor.fetchone()

        if room:
            # Step 3a: Room found — allocate it

            # Insert into allocations table
            cursor.execute("""
                INSERT INTO allocations (student_id, room_id)
                VALUES (%s, %s)
            """, (student["id"], room["id"]))

            # Step 3b: Increase occupied count in rooms
            cursor.execute("""
                UPDATE rooms
                SET occupied = occupied + 1
                WHERE id = %s
            """, (room["id"],))

            # Step 3c: Mark student as allocated
            cursor.execute("""
                UPDATE students
                SET status = 'allocated'
                WHERE id = %s
            """, (student["id"],))

        else:
            # Step 4: No room available — add to waiting list
            cursor.execute("""
                UPDATE students
                SET status = 'waiting'
                WHERE id = %s
            """, (student["id"],))

    conn.commit()
    cursor.close()
    conn.close()


# ─────────────────────────────────────────
# ADMIN: Run Allocation Route
# ─────────────────────────────────────────
@app.route("/allocate")
def allocate():
    run_greedy_allocation()          # trigger greedy algorithm
    return redirect(url_for("result"))


# ─────────────────────────────────────────
# RESULT PAGE
# ─────────────────────────────────────────
@app.route("/result")
def result():
    conn   = get_connection()
    cursor = conn.cursor(dictionary=True)

    # All successful allocations
    cursor.execute("""
        SELECT s.name, s.roll_no, s.year, s.preference,
               r.room_no, r.room_type, r.capacity, r.occupied
        FROM allocations a
        JOIN students s ON a.student_id = s.id
        JOIN rooms    r ON a.room_id    = r.id
    """)
    allocations = cursor.fetchall()

    # Remaining room capacity
    cursor.execute("""
        SELECT room_no, room_type, capacity, occupied,
               (capacity - occupied) AS remaining
        FROM rooms
    """)
    rooms = cursor.fetchall()

    # Waiting list
    cursor.execute("SELECT * FROM students WHERE status = 'waiting'")
    waiting = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("result.html",
                           allocations=allocations,
                           rooms=rooms,
                           waiting=waiting)


# ─────────────────────────────────────────
# RUN APP
# ─────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
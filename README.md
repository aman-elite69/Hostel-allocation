[README.md](https://github.com/user-attachments/files/29241518/README.md)
# 🏠 Hostel Allocation System

A web-based Hostel Allocation System developed using HTML, CSS, Flask, and Python. The system automatically allocates hostel rooms to students based on their room preferences and academic year using a Greedy Algorithm.

## 📌 Features

- Student Registration
- AC / Non-AC Room Preference Selection
- Automatic Room Allocation
- Senior Students Get Higher Priority
- Waiting List Management
- Room Capacity Tracking
- Admin Dashboard
- Allocation Statistics

## 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- SQLite
- Greedy Algorithm

## 📖 How It Works

1. Students register with:
   - Name
   - Roll Number
   - Academic Year
   - Room Preference (AC / Non-AC)

2. Admin adds available rooms.

3. Students are sorted by priority:
   - 4th Year
   - 3rd Year
   - 2nd Year
   - 1st Year

4. The Greedy Algorithm assigns the first available room matching the student's preference.

5. If no suitable room is available, the student is added to the waiting list.

## 🧠 Algorithm Used

### Greedy Algorithm

The system allocates rooms by selecting the first available room that satisfies a student's preference.

Advantages:
- Fast execution
- Easy implementation
- Efficient for hostel allocation problems

Time Complexity:
- O(n × m)

Where:
- n = Number of Students
- m = Number of Rooms

## 📂 Project Structure

```text
hostel-allocation/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── student_register.html
│   └── result.html
│
├── app.py
├── database.db
└── README.md
```

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/abhishek-yadav31/hostel-allocation.git
```

### 2. Open the Project Folder

```bash
cd hostel-allocation
```

### 3. Install Dependencies

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## 📊 System Modules

### 🎓 Student Module
- Student Registration
- Room Preference Selection
- View Allocation Status

### 🛠️ Admin Module
- Manage Rooms
- View Students
- Run Allocation
- Check Waiting List

## 🎯 Future Enhancements

- Student Login and Authentication
- Email Notifications
- Hostel Fee Management
- PDF Report Generation
- Multi-Hostel Support
- AI-Based Room Recommendation

## 👨‍💻 Team Members

- Aman Dhiman (0241BTCS069)
- Abhishek Yadav (0241BTCS077)
- Abhiyagya Yadav (0241BTCS061)

## 🤝 Contribution

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Commit your changes
5. Push to your branch
6. Create a Pull Request

## 📄 License

This project is developed for educational and academic purposes.





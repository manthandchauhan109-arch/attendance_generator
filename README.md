# 📋 Attendance Generator

A multi-page **Student & Attendance Management** web app built with Python, [Streamlit](https://streamlit.io/), and Pandas. It uses `st.navigation` and `st.Page` to organize student registration and daily attendance recording into separate pages backed by CSV storage.

## Features

- **Multi-Page Navigation (`st.navigation` / `st.Page`)**:
  - **Add Student (`add_student.py`)**: Register new students with name, address, email, and phone number (`student.csv`), preserving phone numbers as strings.
  - **Generate Attendance (`generat_attendance.py`)**: Record attendance entries with a unique attendance ID, roll number, student name, and today's date (`attendance.csv`), preventing duplicate attendance IDs.
- **Live Data Preview**: Displays the updated student or attendance table immediately after submission.

## Project Structure

```text
attendance.generator/
├── main.py                        # Root navigation entrypoint
├── final/                         # Complete runnable multi-page app
│   ├── main.py                    # Navigation entrypoint (loads pages in final/)
│   ├── add_student.py             # Add student page (writes student.csv)
│   └── generat_attendance.py      # Attendance entry page (writes attendance.csv)
├── other/                         # Earlier draft scripts
│   ├── add.py
│   ├── add_student.py
│   └── generat_attendance.py
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # Project documentation
```

## Prerequisites

- Python 3.8+
- `streamlit`
- `pandas`

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/attendance_generator.git
   cd attendance_generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   Since `st.Page` expects `add_student.py` and `generat_attendance.py` in the same folder as `main.py`, run the `final/` entrypoint:
   ```bash
   streamlit run final/main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Code Overview

- **`main.py` / `final/main.py`**: Configures `st.Page` entries (`add_student.py` and `generat_attendance.py`) and runs `st.navigation`.
- **`final/add_student.py`**: Loads `student.csv` via `load_students()`, validates required fields (`name`, `email`, `phone`), appends new rows, and saves back to CSV.
- **`final/generat_attendance.py`**: Loads `attendance.csv` via `load_attendance()`, checks for duplicate attendance IDs, stamps the current date (`date.today().isoformat()`), and saves back to CSV.

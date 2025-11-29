"""data_module.py
Contains data and accessor functions for the chatbot.
Data is stored in simple dictionaries for ease of copying into VS Code.
"""
from typing import Dict, List

# Example student database keyed by student id (string)
STUDENTS = {
    "S101": {
        "name": "Arishta Jaiswal",
        "department": "Computer Science & Engineering",
        "year": "3rd Year",
        "email": "arishta@example.edu",
        "phone": "+91-70000XXXXX"
    },
    "S102": {
        "name": "Gibran",
        "department": "Computer Science & Engineering",
        "year": "3rd Year",
        "email": "gibran@example.edu",
        "phone": "+91-70000YYYYY"
    }
    # Add more student entries as needed
}

# Timetable sample: mapping student id or course to schedule list
TIMETABLE = {
    "default": [
        {"day": "Monday", "time": "9:00-10:00", "course": "Data Structures", "venue": "A-101"},
        {"day": "Monday", "time": "10:00-11:00", "course": "AI Basics", "venue": "A-102"},
        {"day": "Tuesday", "time": "11:00-12:00", "course": "Operating Systems", "venue": "A-201"}
    ],
    # You can add per-student or per-course timetables
    "S101": [
        {"day": "Monday", "time": "9:00-10:00", "course": "Data Structures", "venue": "A-101"},
        {"day": "Wednesday", "time": "14:00-15:00", "course": "Machine Learning", "venue": "A-301"}
    ]
}

# Notices and events
NOTICES = [
    {"id": "N001", "title": "Semester Exams", "date": "2025-12-15", "content": "Semester exams will start from Dec 15. Check the portal for details."},
    {"id": "N002", "title": "Guest Lecture on AI", "date": "2025-11-25", "content": "A guest lecture on 'AI in Healthcare' will be held in the Seminar Hall."}
]

# FAQs: list of (question, answer)
FAQS = [
    ("how to register for courses", "To register for courses, visit the student portal > Registration. If you face issues, contact the registrar."),
    ("what is the semester start date", "The semester starts on 1st August. Check official notices for any updates."),
    ("how to apply for leave", "To apply for leave, fill the leave form on the portal and get it approved by your mentor."),
    ("where is the library", "The main library is in the East wing, ground floor. Opening hours: 8AM to 8PM.")
]

# --- Accessor functions ---
def get_student_details(student_id: str = None):
    """Return student details. If student_id is None, return a sample list."""
    if student_id:
        return STUDENTS.get(student_id, None)
    return STUDENTS

def get_timetable(student_id: str = None):
    """Return timetable; if specific student not found, return default.""
    if student_id and student_id in TIMETABLE:
        return TIMETABLE[student_id]
    return TIMETABLE.get('default', [])

def get_notices() -> List[Dict]:
    return NOTICES

def get_faqs():
    """Return the FAQ list as (question, answer) tuples."""
    return FAQS

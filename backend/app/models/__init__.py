"""Database models for CampusCore ERP"""
from .user import User
from .student import Student
from .faculty import Faculty
from .department import Department
from .course import Course
from .subject import Subject
from .timetable import Timetable
from .attendance import Attendance
from .marks import Marks
from .fees import Fees
from .notice import Notice
from .parent import Parent

__all__ = [
    'User',
    'Student',
    'Faculty',
    'Department',
    'Course',
    'Subject',
    'Timetable',
    'Attendance',
    'Marks',
    'Fees',
    'Notice',
    'Parent',
]

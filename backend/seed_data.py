"""Seed database with demo data"""
import os
from datetime import datetime, date, time
from app import create_app, db
from app.models.user import User, RoleEnum
from app.models.student import Student
from app.models.faculty import Faculty
from app.models.department import Department
from app.models.course import Course
from app.models.subject import Subject
from app.models.timetable import Timetable, DayOfWeek
from app.models.attendance import Attendance, AttendanceStatus
from app.models.marks import Marks, ExamType
from app.models.fees import Fees, FeeStatus
from app.models.notice import Notice, NoticeVisibility

def seed_data():
    """Seed database with demo data"""
    app = create_app('development')
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Clear existing data
        db.session.query(User).delete()
        db.session.query(Department).delete()
        db.session.commit()
        
        # Create admin user
        admin = User(
            name='Admin User',
            email='admin@campus.edu',
            role=RoleEnum.SUPER_ADMIN,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.flush()
        
        # Create departments
        dept_cse = Department(name='Computer Science', code='CSE', hod_id=None)
        dept_ec = Department(name='Electronics', code='EC', hod_id=None)
        db.session.add_all([dept_cse, dept_ec])
        db.session.flush()
        
        # Create courses
        course_btech = Course(
            name='B.Tech Computer Science',
            code='BTECH-CS',
            department_id=dept_cse.id,
            total_semesters=8,
            credits=160
        )
        db.session.add(course_btech)
        db.session.flush()
        
        # Create faculty
        faculty_user = User(
            name='Dr. John Smith',
            email='faculty@campus.edu',
            role=RoleEnum.FACULTY,
            is_active=True
        )
        faculty_user.set_password('faculty123')
        db.session.add(faculty_user)
        db.session.flush()
        
        faculty = Faculty(
            user_id=faculty_user.id,
            employee_id='FAC001',
            department_id=dept_cse.id,
            designation='Assistant Professor',
            joining_date=date(2020, 1, 15),
            phone='9999999999',
            specialization='Data Science'
        )
        db.session.add(faculty)
        db.session.flush()
        
        # Create subjects
        subject_python = Subject(
            name='Python Programming',
            code='CS101',
            course_id=course_btech.id,
            semester=1,
            credits=4,
            faculty_id=faculty.id
        )
        db.session.add(subject_python)
        db.session.flush()
        
        # Create timetable
        timetable = Timetable(
            subject_id=subject_python.id,
            batch='2024-2025',
            day_of_week=DayOfWeek.MONDAY,
            start_time=time(9, 0, 0),
            end_time=time(10, 30, 0),
            room_no='A101'
        )
        db.session.add(timetable)
        db.session.flush()
        
        # Create students
        for i in range(5):
            student_user = User(
                name=f'Student {i+1}',
                email=f'student{i+1}@campus.edu',
                role=RoleEnum.STUDENT,
                is_active=True
            )
            student_user.set_password('student123')
            db.session.add(student_user)
            db.session.flush()
            
            student = Student(
                user_id=student_user.id,
                roll_no=f'CS001{i+1}',
                branch='CSE',
                semester=1,
                batch='2024-2025',
                phone=f'999999999{i}',
                guardian_name=f'Parent {i+1}',
                guardian_phone=f'888888888{i}'
            )
            db.session.add(student)
            db.session.flush()
            
            # Create attendance records
            for day in range(1, 11):
                status = AttendanceStatus.PRESENT if day % 2 == 0 else AttendanceStatus.ABSENT
                attendance = Attendance(
                    student_id=student.id,
                    subject_id=subject_python.id,
                    date=date(2025, 1, day),
                    status=status
                )
                db.session.add(attendance)
            
            # Create marks
            marks = Marks(
                student_id=student.id,
                subject_id=subject_python.id,
                exam_type=ExamType.INTERNAL,
                marks_obtained=75 + i*3,
                max_marks=100,
                semester=1,
                grade='A' if i % 2 == 0 else 'B+'
            )
            db.session.add(marks)
            
            # Create fees
            fee = Fees(
                student_id=student.id,
                amount=50000,
                due_date=date(2025, 3, 15),
                paid_date=date(2025, 2, 15) if i % 2 == 0 else None,
                amount_paid=50000 if i % 2 == 0 else 0,
                status=FeeStatus.PAID if i % 2 == 0 else FeeStatus.UNPAID,
                fee_type='Tuition',
                semester=1,
                payment_method='Online' if i % 2 == 0 else None
            )
            db.session.add(fee)
        
        # Create parent
        parent_user = User(
            name='Parent User',
            email='parent@campus.edu',
            role=RoleEnum.PARENT,
            is_active=True
        )
        parent_user.set_password('parent123')
        db.session.add(parent_user)
        db.session.flush()
        
        from app.models.parent import Parent
        parent = Parent(
            user_id=parent_user.id,
            student_id=1,
            relation='Father'
        )
        db.session.add(parent)
        
        # Create notices
        notice = Notice(
            title='Welcome to CampusCore ERP',
            content='Welcome to the new College ERP Management System. This system will help us manage all academic activities efficiently.',
            posted_by=admin.id,
            visibility=NoticeVisibility.ALL,
            is_urgent=True
        )
        db.session.add(notice)
        
        db.session.commit()
        print('✅ Database seeded successfully!')
        print('\nDemo Credentials:')
        print('Admin: admin@campus.edu / admin123')
        print('Faculty: faculty@campus.edu / faculty123')
        print('Student: student1@campus.edu / student123')
        print('Parent: parent@campus.edu / parent123')

if __name__ == '__main__':
    seed_data()

# CampusCore ERP - Complete College Management System

A production-ready Enterprise Resource Planning (ERP) system for colleges with comprehensive modules for student management, faculty coordination, attendance tracking, marks management, fee collection, and more.

## 🎯 Features

### Core Modules
- **Authentication**: JWT-based secure login with role-based access
- **Student Management**: Registration, profile management, attendance, marks, fees
- **Faculty Management**: Profile, subject assignment, attendance marking, grade entry
- **Attendance System**: Mark and track student attendance by subject
- **Marks & Grading**: Upload marks, calculate CGPA, automatic grading
- **Fee Management**: Fee structure, payment tracking, receipt generation
- **Timetable**: Create and view class schedules with conflict detection
- **Notice Board**: Post and view announcements with role-based visibility
- **Admin Dashboard**: Comprehensive analytics and reporting

### Roles & Access Control
- **Super Admin**: Full system access
- **Faculty**: Mark attendance, upload marks, post notices
- **Student**: View grades, attendance, fees, timetable
- **Parent**: Read-only view of child's academic data

## 🛠 Tech Stack

**Backend:**
- Flask 2.3.3
- PostgreSQL 15
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Flask-CORS
- Redis (optional caching)

**Frontend:**
- React 18.2
- Tailwind CSS
- React Router v6
- Axios
- Recharts (analytics)
- React Hook Form + Zod

**Deployment:**
- Docker & Docker Compose
- PostgreSQL database
- nginx (optional reverse proxy)

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker & Docker Compose (for containerized setup)
- Git

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repo-url>
cd ERP-SYSTEM

# Build and start all services
docker-compose up -d

# Create initial database
docker-compose exec backend flask db upgrade

# Seed demo data (optional)
docker-compose exec backend python seed_data.py
```

Access the application:
- Frontend: http://localhost:5173
- API: http://localhost:5000
- Database: localhost:5432

### Option 2: Local Development

**Backend Setup:**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with your database URL and settings

# Create database
flask db upgrade

# Run development server
python run.py
```

**Frontend Setup:**
```bash
cd frontend

# Install dependencies
npm install

# Create environment file
echo "VITE_API_BASE_URL=http://localhost:5000" > .env

# Run development server
npm run dev
```

## 📝 Environment Variables

### Backend (.env)
```env
FLASK_ENV=development
DEBUG=True
SECRET_KEY=your-secret-key-change-in-production
JWT_SECRET_KEY=your-jwt-secret-key

# Database
DATABASE_URL=postgresql://postgres:password@localhost:5432/campus_core_dev

# CORS
CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# Email (for notifications)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Frontend (.env)
```env
VITE_API_BASE_URL=http://localhost:5000
```

## 📚 Database Schema

### Core Tables

**Users**
```sql
id, name, email, password_hash, role, is_active, created_at, updated_at
```

**Students**
```sql
id, user_id, roll_no, branch, semester, batch, date_of_birth, phone, 
address, guardian_name, guardian_phone, photo_url, created_at
```

**Faculty**
```sql
id, user_id, employee_id, department_id, designation, joining_date, 
phone, specialization, qualifications, office_location, created_at
```

**Departments**
```sql
id, name, code, hod_id, description, created_at
```

**Courses**
```sql
id, name, code, department_id, total_semesters, credits, 
description, is_active, created_at
```

**Subjects**
```sql
id, name, code, course_id, semester, credits, faculty_id, 
description, created_at
```

**Attendance**
```sql
id, student_id, subject_id, date, status (PRESENT/ABSENT/LEAVE), 
remarks, created_at
```

**Marks**
```sql
id, student_id, subject_id, exam_type (INTERNAL/MIDTERM/FINAL/PRACTICAL), 
marks_obtained, max_marks, semester, grade, remarks, created_at
```

**Fees**
```sql
id, student_id, amount, due_date, paid_date, amount_paid, 
status (PAID/UNPAID/PARTIAL), fee_type, semester, 
payment_method, receipt_no, created_at
```

**Notices**
```sql
id, title, content, posted_by, visibility (ALL/STUDENTS/FACULTY/ADMIN), 
is_urgent, attachments, created_at, updated_at
```

**Timetable**
```sql
id, subject_id, batch, day_of_week, start_time, end_time, 
room_no, academic_year, created_at
```

**Parents**
```sql
id, user_id, student_id, relation, phone, address, created_at
```

## 🔌 API Endpoints

### Authentication
```
POST   /api/auth/register          - Register new user
POST   /api/auth/login             - User login
POST   /api/auth/logout            - User logout
GET    /api/auth/me                - Get current user
POST   /api/auth/refresh           - Refresh token
POST   /api/auth/change-password   - Change password
```

### Students
```
GET    /api/students/              - List all students (admin)
POST   /api/students/              - Create student (admin)
GET    /api/students/:id           - Get student details
PUT    /api/students/:id           - Update student
GET    /api/students/:id/attendance   - Student attendance
GET    /api/students/:id/marks        - Student marks
GET    /api/students/:id/fees         - Student fees
```

### Faculty
```
GET    /api/faculty/               - List faculty
POST   /api/faculty/               - Create faculty (admin)
GET    /api/faculty/:id            - Get faculty details
PUT    /api/faculty/:id            - Update faculty
GET    /api/faculty/:id/subjects   - Faculty subjects
DELETE /api/faculty/:id            - Delete faculty (admin)
```

### Attendance
```
POST   /api/attendance/mark        - Mark attendance
GET    /api/attendance/report      - Get attendance report
GET    /api/attendance/student/:id - Student attendance by subject
```

### Marks
```
POST   /api/marks/upload           - Upload marks
GET    /api/marks/student/:id      - Student marks
GET    /api/marks/student/:id/cgpa - Calculate CGPA
GET    /api/marks/subject/:id/batch/:batch - Batch marks
```

### Fees
```
GET    /api/fees/student/:id       - Student fees
POST   /api/fees/                  - Create fee
POST   /api/fees/pay               - Process payment
GET    /api/fees/pending           - Pending fees
GET    /api/fees/overdue           - Overdue fees
```

### Notices
```
GET    /api/notices/               - Get notices
POST   /api/notices/               - Create notice
GET    /api/notices/:id            - Get notice details
PUT    /api/notices/:id            - Update notice
DELETE /api/notices/:id            - Delete notice
GET    /api/notices/urgent         - Get urgent notices
```

### Timetable
```
GET    /api/timetable/             - Get timetable
POST   /api/timetable/             - Create slot (admin)
GET    /api/timetable/batch/:batch - Batch timetable
PUT    /api/timetable/:id          - Update slot
DELETE /api/timetable/:id          - Delete slot
POST   /api/timetable/conflicts/check - Check conflicts
```

### Admin
```
GET    /api/admin/dashboard        - Dashboard stats
GET    /api/admin/departments      - List departments
POST   /api/admin/departments      - Create department
GET    /api/admin/courses          - List courses
POST   /api/admin/courses          - Create course
GET    /api/admin/fee-report       - Fee report
```

## 🔐 Security Features

- ✅ JWT-based authentication with httpOnly cookies
- ✅ Password hashing with bcrypt
- ✅ Role-Based Access Control (RBAC)
- ✅ SQL injection prevention via ORM
- ✅ CORS protection
- ✅ Rate limiting on auth endpoints
- ✅ Input validation on all endpoints
- ✅ Secure environment variable management

## 📊 API Response Format

All endpoints return standardized JSON responses:

```json
{
  "success": true,
  "data": { },
  "message": "Operation successful"
}
```

Error responses:
```json
{
  "success": false,
  "message": "Error description"
}
```

## 🎨 Frontend Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Dark/Light Mode**: Theme switching (extensible)
- **Toast Notifications**: Real-time user feedback
- **Loading States**: Skeleton screens for better UX
- **Form Validation**: Client and server-side validation
- **Charts & Analytics**: Recharts for data visualization
- **Protected Routes**: Role-based route guards

## 📦 Deployment

### Production Docker Setup
```bash
# Build production images
docker-compose -f docker-compose.yml build

# Deploy
docker-compose -f docker-compose.yml up -d

# Run migrations
docker-compose exec backend flask db upgrade
```

### Environment for Production
```env
FLASK_ENV=production
DEBUG=False
JWT_COOKIE_SECURE=True
JWT_COOKIE_CSRF_PROTECT=True
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📖 Project Structure

```
ERP-SYSTEM/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # App factory
│   │   ├── config.py            # Configuration
│   │   ├── models/              # SQLAlchemy models
│   │   ├── routes/              # API blueprints
│   │   ├── services/            # Business logic
│   │   ├── schemas/             # Data validation
│   │   └── utils/               # Helpers & decorators
│   ├── migrations/              # Database migrations
│   ├── tests/
│   ├── requirements.txt
│   ├── run.py
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── pages/               # Route components
│   │   ├── components/          # Reusable UI components
│   │   ├── context/             # Auth context
│   │   ├── hooks/               # Custom hooks
│   │   ├── api/                 # API client
│   │   ├── utils/               # Helper functions
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── tailwind.config.js
│
├── docker-compose.yml
└── README.md
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🎓 Demo Credentials

Use these credentials to test the system:

```
Admin Account:
  Email: admin@campus.edu
  Password: admin123

Faculty Account:
  Email: faculty@campus.edu
  Password: faculty123

Student Account:
  Email: student@campus.edu
  Password: student123

Parent Account:
  Email: parent@campus.edu
  Password: parent123
```

## 📞 Support

For issues, questions, or feature requests, please create an issue on the repository.

## 🔮 Future Enhancements

- [ ] SMS notifications for important updates
- [ ] Mobile app (React Native)
- [ ] Advanced analytics and reporting
- [ ] Integration with payment gateways
- [ ] Video conference integration for online classes
- [ ] Library management module
- [ ] Hostel management module
- [ ] Placement cell integration
- [ ] Multi-language support
- [ ] Advanced search and filtering

---

**Built with ❤️ for educational institutions worldwide**

# Enhanced Face Recognition Attendance System with Timetable Integration

## New Features:
- Automatic subject detection based on current time
- Student registration with roll numbers and class details
- Detailed attendance records with subject, teacher, and period information
- Timetable integration for accurate class tracking
- Subject-wise attendance reports

## Files Structure:
- enhanced_launcher.py         -> Main entry point
- enhanced_admin_system.py     -> Admin panel with student registration
- enhanced_user_system.py      -> User panel with timetable integration
- requirements.txt             -> Required packages

## Installation:
1. Install Python packages:
   pip install -r requirements.txt

2. Run the enhanced system:
   python enhanced_launcher.py

## Your Timetable (Pre-configured):
Time Slot: 10:00-10:40 | Web Development using Frameworks | Nisar Iqbal Wani Sir
Time Slot: 10:40-11:20 | Web Development using Frameworks | Nisar Iqbal Wani Sir
Time Slot: 11:20-12:00 | Data Analysis and Algorithm | Bilal Sir
Time Slot: 12:00-12:40 | Software Engineering | Ma'am
Time Slot: 12:40-13:20 | Break | —
Time Slot: 13:20-14:00 | Operating System | Nisar Ahmad Kangoo Sir
Time Slot: 14:00-15:20 | Lab - DAA/OS | —
Time Slot: 15:20-16:00 | Project | —

## ADMIN WORKFLOW:

### 1. Register Students:
- Enter student name, roll number, and class
- Capture face images (30+ recommended)
- System stores student database with details

### 2. Train Model:
- Train AI model with collected face data
- Required after registering new students

### 3. View Reports:
- See attendance by subject
- Export detailed Excel reports
- View current subject information

## USER WORKFLOW:

### 1. Automatic Subject Detection:
- System detects current subject based on time
- Shows current class, teacher, and period
- Only allows attendance during scheduled classes

### 2. Enhanced Attendance:
- Face recognition marks attendance automatically
- Records: Name, Roll No, Subject, Teacher, Time, Date
- Prevents duplicate entries per subject per day

### 3. Detailed Reports:
- View today's attendance for all subjects
- See current subject attendance
- Subject-wise attendance tracking

## Output Files:

### Daily Text Files:
Format: Name,Roll_No,Date,Time,Subject,Teacher,Type
Example: John Doe,CS001,2025-09-18,10:15:30,Web Development using Frameworks,Nisar Iqbal Wani Sir,Lab & Class

### Excel Report:
Columns: Date, Time, Day, Student_Name, Roll_Number, Class, Subject, Teacher, Class_Type, Period

### Database Files:
- models/student_database.json (student information)
- models/attendance_records.json (all attendance data)
- timetables/class_timetable.json (schedule data)

## Key Improvements:

1. **Student Management**: Full student profiles with roll numbers
2. **Timetable Integration**: Automatic subject detection
3. **Detailed Records**: Complete attendance information
4. **Subject Tracking**: Attendance per subject per day
5. **Enhanced Reports**: Comprehensive Excel exports
6. **Break Detection**: No attendance during break times
7. **Period Validation**: Only marks attendance during scheduled classes

## Usage Tips:

- Run attendance system only during scheduled class times
- Admin should register all students before first use
- Train model after adding new students
- System automatically prevents duplicate attendance per subject per day
- Break periods are automatically skipped

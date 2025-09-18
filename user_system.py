import cv2
import os
import numpy as np
from datetime import datetime, time
import pandas as pd
import json

class EnhancedAttendanceSystem:
    def __init__(self):
        # Initialize face cascade and recognizer
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

        # Data storage
        self.face_id_to_student = {}
        self.attendance_records = {}
        self.timetable = {}
        self.model_trained = False

        # Create necessary directories
        self.create_directories()

        # Load existing data
        self.load_student_mapping()
        self.load_attendance_records()
        self.load_timetable()

    def create_directories(self):
        """Create necessary directories"""
        directories = ['attendance_files']
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)

    def load_student_mapping(self):
        """Load student ID to details mapping"""
        try:
            with open('models/student_database.json', 'r') as f:
                data = json.load(f)
                # Convert string keys back to int
                self.face_id_to_student = {int(k): v for k, v in data.items()}
                print(f"Loaded {len(self.face_id_to_student)} registered students")
        except FileNotFoundError:
            print("No student database found. Please contact admin.")
        except Exception as e:
            print(f"Error loading student database: {e}")

    def load_timetable(self):
        """Load timetable data"""
        try:
            with open('timetables/class_timetable.json', 'r') as f:
                self.timetable = json.load(f)
                print("Timetable loaded successfully")
        except FileNotFoundError:
            print("No timetable found. Please contact admin.")
        except Exception as e:
            print(f"Error loading timetable: {e}")

    def load_model(self):
        """Load trained model"""
        model_path = 'models/face_model.yml'
        try:
            self.recognizer.read(model_path)
            self.model_trained = True
            print("Model loaded successfully")
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Please contact admin to train the model.")
            return False

    def get_current_subject(self):
        """Get current subject based on time and day"""
        now = datetime.now()
        current_day = now.strftime("%A")
        current_time = now.time()

        if current_day not in self.timetable:
            return None

        for period in self.timetable[current_day]:
            start_time = datetime.strptime(period["time_start"], "%H:%M").time()
            end_time = datetime.strptime(period["time_end"], "%H:%M").time()

            if start_time <= current_time <= end_time:
                return period

        return None

    def generate_attendance_id(self):
        """Generate unique attendance record ID"""
        return f"ATT_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{len(self.attendance_records)}"

    def mark_attendance(self, student_id):
        """Mark attendance for a student with current subject details"""
        now = datetime.now()
        date_string = now.strftime("%Y-%m-%d")
        time_string = now.strftime("%H:%M:%S")
        day_name = now.strftime("%A")

        # Get current subject
        current_subject = self.get_current_subject()
        if not current_subject:
            return False, "No class scheduled at this time"

        # Skip break periods
        if current_subject['subject'].lower() == 'break':
            return False, "Break time - No attendance required"

        # Get student details
        student_info = self.face_id_to_student.get(student_id)
        if not student_info:
            return False, "Student not found in database"

        # Create unique attendance key for this student, date, and subject
        attendance_key = f"{student_info['roll_no']}_{date_string}_{current_subject['subject']}"

        # Check if already marked for this subject today
        for record_id, record in self.attendance_records.items():
            if (record['roll_no'] == student_info['roll_no'] and 
                record['date'] == date_string and 
                record['subject'] == current_subject['subject']):
                return False, f"Already marked for {current_subject['subject']} today"

        # Create detailed attendance record
        attendance_id = self.generate_attendance_id()
        attendance_record = {
            "date": date_string,
            "time": time_string,
            "day": day_name,
            "name": student_info['name'],
            "roll_no": student_info['roll_no'],
            "class": student_info['class'],
            "subject": current_subject['subject'],
            "teacher": current_subject['teacher'],
            "type": current_subject['type'],
            "time_start": current_subject['time_start'],
            "time_end": current_subject['time_end']
        }

        # Store attendance record
        self.attendance_records[attendance_id] = attendance_record

        # Save to files
        self.save_to_txt(attendance_record)
        self.save_to_excel()
        self.save_attendance_records()

        return True, f"Marked for {current_subject['subject']} at {time_string}"

    def save_to_txt(self, record):
        """Save attendance to daily text file with subject details"""
        filename = f"attendance_files/attendance_{record['date']}.txt"
        try:
            with open(filename, "a", encoding='utf-8') as file:
                file.write(f"{record['name']},{record['roll_no']},{record['date']},{record['time']},{record['subject']},{record['teacher']},{record['type']}\n")
        except Exception as e:
            print(f"Error saving to text file: {e}")

    def save_to_excel(self):
        """Save complete attendance to Excel file with full details"""
        try:
            data = []
            for record_id, record in self.attendance_records.items():
                data.append({
                    "Date": record['date'],
                    "Time": record['time'],
                    "Day": record['day'],
                    "Student_Name": record['name'],
                    "Roll_Number": record['roll_no'],
                    "Class": record['class'],
                    "Subject": record['subject'],
                    "Teacher": record['teacher'],
                    "Class_Type": record['type'],
                    "Period": f"{record['time_start']} - {record['time_end']}"
                })

            if data:
                df = pd.DataFrame(data)
                df = df.sort_values(['Date', 'Time'])
                df.to_excel("attendance_files/enhanced_attendance.xlsx", index=False)
        except Exception as e:
            print(f"Error saving to Excel: {e}")

    def save_attendance_records(self):
        """Save attendance records to JSON"""
        try:
            with open('models/attendance_records.json', 'w') as f:
                json.dump(self.attendance_records, f, indent=2)
        except Exception as e:
            print(f"Error saving attendance records: {e}")

    def load_attendance_records(self):
        """Load attendance records from JSON"""
        try:
            with open('models/attendance_records.json', 'r') as f:
                self.attendance_records = json.load(f)
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error loading attendance records: {e}")

    def run_attendance_system(self):
        """Run the enhanced attendance system"""
        if not self.model_trained and not self.load_model():
            print("\nNo trained model found!")
            print("Please contact admin to set up the system.")
            return

        if not self.face_id_to_student:
            print("\nNo registered students found!")
            print("Please contact admin to register students.")
            return

        if not self.timetable:
            print("\nNo timetable found!")
            print("Please contact admin to setup timetable.")
            return

        # Check current subject
        current_subject = self.get_current_subject()
        if not current_subject:
            print("\nNo class scheduled at this time")
            print("Please check the timetable")
            return

        if current_subject['subject'].lower() == 'break':
            print("\nIt's break time! No attendance required.")
            return

        print("\nStarting Enhanced Attendance System...")
        print(f"Current Subject: {current_subject['subject']}")
        print(f"Teacher: {current_subject['teacher']}")
        print(f"Time: {current_subject['time_start']} - {current_subject['time_end']}")
        print(f"Type: {current_subject['type']}")
        print("\nRegistered students:", [info['name'] for info in self.face_id_to_student.values()])
        print("\nPress 'q' to quit")

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not access camera")
            return

        # Recognition parameters
        recognition_threshold = 50
        consecutive_recognitions = {}
        required_consecutive = 3

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture frame")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(100, 100)
            )

            current_time_display = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            for (x, y, w, h) in faces:
                face_img = gray[y:y+h, x:x+w]

                # Recognize face
                student_id, confidence = self.recognizer.predict(face_img)

                # Determine recognition result
                if confidence < recognition_threshold and student_id in self.face_id_to_student:
                    student_info = self.face_id_to_student[student_id]
                    name = student_info['name']
                    roll_no = student_info['roll_no']
                    confidence_percentage = round(100 - confidence, 1)
                    color = (0, 255, 0)  # Green

                    # Track consecutive recognitions
                    if name not in consecutive_recognitions:
                        consecutive_recognitions[name] = 0
                    consecutive_recognitions[name] += 1

                    # Mark attendance after consecutive recognitions
                    if consecutive_recognitions[name] >= required_consecutive:
                        success, message = self.mark_attendance(student_id)
                        if success:
                            print(f"\nATTENDANCE MARKED: {name} ({roll_no}) - {message}")
                        else:
                            print(f"\n{name} ({roll_no}): {message}")
                        consecutive_recognitions[name] = 0  # Reset counter

                    status = f"{name} ({roll_no}) - {confidence_percentage}%"

                else:
                    name = "Unknown"
                    roll_no = ""
                    confidence_percentage = round(100 - confidence, 1) if confidence < 100 else 0
                    color = (0, 0, 255)  # Red
                    status = f"Unknown - {confidence_percentage}%"
                    consecutive_recognitions.clear()  # Clear all counters

                # Draw rectangle and label
                cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

                # Draw name/status background
                label_y = y - 35 if y - 35 > 35 else y + h + 35
                cv2.rectangle(frame, (x, label_y - 25), (x + w, label_y + 5), color, -1)
                cv2.putText(frame, status, (x + 5, label_y - 5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            # Draw system info
            info_height = 120
            cv2.rectangle(frame, (10, 10), (600, info_height), (0, 0, 0), -1)

            cv2.putText(frame, "Enhanced Attendance System", (15, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            cv2.putText(frame, current_time_display, (15, 50), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(frame, f"Subject: {current_subject['subject']}", (15, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
            cv2.putText(frame, f"Teacher: {current_subject['teacher']}", (15, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
            cv2.putText(frame, "Press 'q' to quit", (15, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            cv2.imshow('Enhanced Attendance System', frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()
        print("\nAttendance system stopped")
        self.show_current_subject_attendance()

    def show_current_subject_attendance(self):
        """Show attendance for current subject today"""
        current_subject = self.get_current_subject()
        today = datetime.now().strftime("%Y-%m-%d")

        if not current_subject:
            print("\nNo current subject")
            return

        print(f"\nToday's Attendance for {current_subject['subject']} ({today}):")
        print("-" * 60)

        found_any = False
        for record_id, record in self.attendance_records.items():
            if (record['date'] == today and 
                record['subject'] == current_subject['subject']):
                print(f"{record['name']} ({record['roll_no']}) - {record['time']}")
                found_any = True

        if not found_any:
            print("No attendance recorded for this subject today")

    def view_today_all_subjects(self):
        """View today's attendance for all subjects"""
        today = datetime.now().strftime("%Y-%m-%d")
        print(f"\nToday's Complete Attendance ({today}):")
        print("=" * 80)

        subject_records = {}
        for record_id, record in self.attendance_records.items():
            if record['date'] == today:
                subject = record['subject']
                if subject not in subject_records:
                    subject_records[subject] = []
                subject_records[subject].append(record)

        if not subject_records:
            print("No attendance recorded today")
            return

        for subject, records in subject_records.items():
            print(f"\n{subject.upper()}:")
            print("-" * 40)
            for record in records:
                print(f"  {record['name']} ({record['roll_no']}) - {record['time']} | {record['teacher']}")

def enhanced_user_main():
    """Enhanced user system main loop"""
    system = EnhancedAttendanceSystem()

    while True:
        print("\n" + "="*60)
        print("ENHANCED ATTENDANCE SYSTEM - TIMETABLE INTEGRATED")
        print("="*60)

        # Show current subject info
        current_subject = system.get_current_subject()
        if current_subject:
            if current_subject['subject'].lower() != 'break':
                print(f"CURRENT CLASS: {current_subject['subject']}")
                print(f"Teacher: {current_subject['teacher']} | Time: {current_subject['time_start']}-{current_subject['time_end']}")
            else:
                print("CURRENT: Break Time")
        else:
            print("No class scheduled at this time")

        print("="*60)
        print("1. Mark Attendance (Auto-detect current subject)")
        print("2. View Today's Attendance (All Subjects)")
        print("3. View Current Subject Attendance")
        print("4. Exit")
        print("="*60)

        try:
            choice = input("Enter your choice (1-4): ").strip()

            if choice == '1':
                system.run_attendance_system()

            elif choice == '2':
                system.view_today_all_subjects()

            elif choice == '3':
                system.show_current_subject_attendance()

            elif choice == '4':
                print("\nThank you!")
                break

            else:
                print("\nInvalid choice. Please select 1-4.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    print("Starting Enhanced Attendance System with Timetable Integration...")
    print("Make sure your camera is connected!")
    enhanced_user_main()

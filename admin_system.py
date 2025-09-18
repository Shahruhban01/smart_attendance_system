import cv2
import os
import numpy as np
from datetime import datetime, time
import pandas as pd
import json

class EnhancedAdminSystem:
    def __init__(self):
        # Initialize face cascade and recognizer
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

        # Data storage
        self.face_id_to_student = {}  # Maps face_id to student details
        self.attendance_records = {}
        self.timetable = {}

        # Create necessary directories
        self.create_directories()

        # Load existing data
        self.load_student_mapping()
        self.load_attendance_records()
        self.load_timetable()
        self.setup_default_timetable()

    def create_directories(self):
        """Create necessary directories"""
        directories = ['face_data', 'models', 'attendance_files', 'timetables']
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
                print(f"Created {directory} directory")

    def setup_default_timetable(self):
        """Setup the default timetable from your provided schedule"""
        default_timetable = {
            "Monday": [
                {"time_start": "10:00", "time_end": "10:40", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "10:40", "time_end": "11:20", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "11:20", "time_end": "12:00", "subject": "Data Analysis and Algorithm", "teacher": "Bilal Sir", "type": "Theory"},
                {"time_start": "12:00", "time_end": "12:40", "subject": "Software Engineering", "teacher": "Ma'am", "type": "Theory"},
                {"time_start": "12:40", "time_end": "13:20", "subject": "Break", "teacher": "—", "type": "Break"},
                {"time_start": "13:20", "time_end": "14:00", "subject": "Operating System", "teacher": "Nisar Ahmad Kangoo Sir", "type": "Theory"},
                {"time_start": "14:00", "time_end": "15:20", "subject": "Lab - DAA/OS", "teacher": "—", "type": "Lab"},
                {"time_start": "15:20", "time_end": "16:00", "subject": "Project", "teacher": "—", "type": "Project"}
            ],
            "Tuesday": [
                {"time_start": "10:00", "time_end": "10:40", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "10:40", "time_end": "11:20", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "11:20", "time_end": "12:00", "subject": "Data Analysis and Algorithm", "teacher": "Bilal Sir", "type": "Theory"},
                {"time_start": "12:00", "time_end": "12:40", "subject": "Software Engineering", "teacher": "Ma'am", "type": "Theory"},
                {"time_start": "12:40", "time_end": "13:20", "subject": "Break", "teacher": "—", "type": "Break"},
                {"time_start": "13:20", "time_end": "14:00", "subject": "Operating System", "teacher": "Nisar Ahmad Kangoo Sir", "type": "Theory"},
                {"time_start": "14:00", "time_end": "15:20", "subject": "Lab - DAA/OS", "teacher": "—", "type": "Lab"},
                {"time_start": "15:20", "time_end": "16:00", "subject": "Project", "teacher": "—", "type": "Project"}
            ],
            "Wednesday": [
                {"time_start": "10:00", "time_end": "10:40", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "10:40", "time_end": "11:20", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "11:20", "time_end": "12:00", "subject": "Data Analysis and Algorithm", "teacher": "Bilal Sir", "type": "Theory"},
                {"time_start": "12:00", "time_end": "12:40", "subject": "Software Engineering", "teacher": "Ma'am", "type": "Theory"},
                {"time_start": "12:40", "time_end": "13:20", "subject": "Break", "teacher": "—", "type": "Break"},
                {"time_start": "13:20", "time_end": "14:00", "subject": "Operating System", "teacher": "Nisar Ahmad Kangoo Sir", "type": "Theory"},
                {"time_start": "14:00", "time_end": "15:20", "subject": "Lab - DAA/OS", "teacher": "—", "type": "Lab"},
                {"time_start": "15:20", "time_end": "16:00", "subject": "Project", "teacher": "—", "type": "Project"}
            ],
            "Thursday": [
                {"time_start": "10:00", "time_end": "10:40", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "10:40", "time_end": "11:20", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "11:20", "time_end": "12:00", "subject": "Data Analysis and Algorithm", "teacher": "Bilal Sir", "type": "Theory"},
                {"time_start": "12:00", "time_end": "12:40", "subject": "Software Engineering", "teacher": "Ma'am", "type": "Theory"},
                {"time_start": "12:40", "time_end": "13:20", "subject": "Break", "teacher": "—", "type": "Break"},
                {"time_start": "13:20", "time_end": "14:00", "subject": "Operating System", "teacher": "Nisar Ahmad Kangoo Sir", "type": "Theory"},
                {"time_start": "14:00", "time_end": "15:20", "subject": "Lab - DAA/OS", "teacher": "—", "type": "Lab"},
                {"time_start": "15:20", "time_end": "16:00", "subject": "Project", "teacher": "—", "type": "Project"}
            ],
            "Friday": [
                {"time_start": "10:00", "time_end": "10:40", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "10:40", "time_end": "11:20", "subject": "Web Development using Frameworks", "teacher": "Nisar Iqbal Wani Sir", "type": "Lab & Class"},
                {"time_start": "11:20", "time_end": "12:00", "subject": "Data Analysis and Algorithm", "teacher": "Bilal Sir", "type": "Theory"},
                {"time_start": "12:00", "time_end": "12:40", "subject": "Software Engineering", "teacher": "Ma'am", "type": "Theory"},
                {"time_start": "12:40", "time_end": "13:20", "subject": "Break", "teacher": "—", "type": "Break"},
                {"time_start": "13:20", "time_end": "14:00", "subject": "Operating System", "teacher": "Nisar Ahmad Kangoo Sir", "type": "Theory"},
                {"time_start": "14:00", "time_end": "15:20", "subject": "Lab - DAA/OS", "teacher": "—", "type": "Lab"},
                {"time_start": "15:20", "time_end": "16:00", "subject": "Project", "teacher": "—", "type": "Project"}
            ]
        }

        if not self.timetable:
            self.timetable = default_timetable
            self.save_timetable()
            print("Default timetable setup completed")

    def get_next_student_id(self):
        """Get next available student ID"""
        if not self.face_id_to_student:
            return 1
        return max(self.face_id_to_student.keys()) + 1

    def register_student(self, name, roll_no, class_name="5th Semester"):
        """Register a new student with face data collection"""
        student_id = self.get_next_student_id()

        print(f"\nRegistering student: {name}")
        print(f"Roll Number: {roll_no}")
        print(f"Class: {class_name}")
        print("\nInstructions:")
        print("- Look directly at the camera")
        print("- Move your face slightly (left, right, up, down)")
        print("- Press SPACE to capture when you see the green rectangle")
        print("- Press ESC when done (minimum 30 images recommended)")
        print("\nStarting camera...")

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not access camera")
            return False

        count = 0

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

            # Draw rectangles around detected faces
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(frame, f"Press SPACE to capture", 
                           (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

            # Display information
            cv2.putText(frame, f"Student: {name} | Roll: {roll_no}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, f"Images captured: {count}", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "ESC: Finish | SPACE: Capture", 
                       (10, frame.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            cv2.imshow('Admin - Student Registration', frame)

            key = cv2.waitKey(1) & 0xFF

            if key == 27:  # ESC key
                break
            elif key == 32:  # SPACE key
                if len(faces) > 0:
                    for (x, y, w, h) in faces:
                        count += 1
                        # Save face image
                        face_img = gray[y:y+h, x:x+w]
                        filename = f"face_data/Student.{student_id}.{count}.jpg"
                        cv2.imwrite(filename, face_img)
                        print(f"Captured image {count}")
                        break  # Only capture one face per press
                else:
                    print("No face detected! Please position your face in the camera.")

        cap.release()
        cv2.destroyAllWindows()

        if count > 0:
            # Save student details
            student_info = {
                "name": name,
                "roll_no": roll_no,
                "class": class_name,
                "registration_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            self.face_id_to_student[student_id] = student_info
            self.save_student_mapping()
            print(f"\nSuccessfully registered {name} (Roll: {roll_no})")
            print(f"Captured {count} face images")
            print("Please train the model before using attendance system.")
            return True
        else:
            print("No images captured!")
            return False

    def save_student_mapping(self):
        """Save student ID to details mapping"""
        try:
            with open('models/student_database.json', 'w') as f:
                # Convert int keys to string for JSON
                data = {str(k): v for k, v in self.face_id_to_student.items()}
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving student database: {e}")

    def load_student_mapping(self):
        """Load student ID to details mapping"""
        try:
            with open('models/student_database.json', 'r') as f:
                data = json.load(f)
                # Convert string keys back to int
                self.face_id_to_student = {int(k): v for k, v in data.items()}
                print(f"Loaded {len(self.face_id_to_student)} registered students")
        except FileNotFoundError:
            print("No existing student database found")
        except Exception as e:
            print(f"Error loading student database: {e}")

    def save_timetable(self):
        """Save timetable data"""
        try:
            with open('timetables/class_timetable.json', 'w') as f:
                json.dump(self.timetable, f, indent=2)
        except Exception as e:
            print(f"Error saving timetable: {e}")

    def load_timetable(self):
        """Load timetable data"""
        try:
            with open('timetables/class_timetable.json', 'r') as f:
                self.timetable = json.load(f)
        except FileNotFoundError:
            print("No existing timetable found")
        except Exception as e:
            print(f"Error loading timetable: {e}")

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

    def train_model(self):
        """Train the face recognition model"""
        if not os.path.exists('face_data'):
            print("No face data directory found!")
            return False

        print("\nPreparing training data...")
        faces = []
        labels = []

        # Load all face images
        for filename in os.listdir('face_data'):
            if filename.endswith('.jpg'):
                try:
                    # Extract student ID from filename: Student.ID.COUNT.jpg
                    parts = filename.split('.')
                    student_id = int(parts[1])

                    # Load and process image
                    img_path = os.path.join('face_data', filename)
                    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

                    if img is not None:
                        faces.append(img)
                        labels.append(student_id)

                except (ValueError, IndexError) as e:
                    print(f"Skipping invalid filename: {filename}")
                    continue

        if len(faces) == 0:
            print("No valid training images found!")
            return False

        print(f"Training with {len(faces)} images...")

        try:
            # Train the recognizer
            self.recognizer.train(faces, np.array(labels))

            # Save the trained model
            model_path = 'models/face_model.yml'
            self.recognizer.save(model_path)

            print(f"Model training completed successfully!")
            print(f"Model saved to: {model_path}")
            print(f"Trained for {len(set(labels))} students")

            return True

        except Exception as e:
            print(f"Error during training: {e}")
            return False

    def load_attendance_records(self):
        """Load attendance records from JSON"""
        try:
            with open('models/attendance_records.json', 'r') as f:
                self.attendance_records = json.load(f)
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error loading attendance records: {e}")

    def view_timetable(self):
        """View current timetable"""
        if not self.timetable:
            print("\nNo timetable found")
            return

        print("\nCURRENT TIMETABLE")
        print("=" * 80)

        for day, periods in self.timetable.items():
            print(f"\n{day.upper()}:")
            print("-" * 50)
            for period in periods:
                print(f"{period['time_start']} - {period['time_end']} | {period['subject']} | {period['teacher']} | {period['type']}")

    def view_students(self):
        """View all registered students"""
        if not self.face_id_to_student:
            print("\nNo students registered yet")
            return

        print("\nREGISTERED STUDENTS")
        print("=" * 60)
        for student_id, info in self.face_id_to_student.items():
            print(f"ID: {student_id} | Name: {info['name']} | Roll: {info['roll_no']} | Class: {info['class']}")

    def view_attendance_by_subject(self):
        """View attendance records grouped by subject"""
        if not self.attendance_records:
            print("\nNo attendance records found")
            return

        print("\nATTENDANCE BY SUBJECT")
        print("=" * 80)

        subject_attendance = {}

        for record_id, record in self.attendance_records.items():
            subject = record.get('subject', 'Unknown')
            if subject not in subject_attendance:
                subject_attendance[subject] = []
            subject_attendance[subject].append(record)

        for subject, records in subject_attendance.items():
            print(f"\n{subject.upper()}:")
            print("-" * 50)
            for record in records:
                print(f"  {record['date']} {record['time']} | {record['name']} ({record['roll_no']}) | {record['teacher']}")

    def export_detailed_report(self):
        """Export detailed attendance report"""
        try:
            if not self.attendance_records:
                print("No attendance records to export")
                return

            data = []
            for record_id, record in self.attendance_records.items():
                data.append({
                    "Date": record['date'],
                    "Time": record['time'],
                    "Day": record['day'],
                    "Student_Name": record['name'],
                    "Roll_Number": record['roll_no'],
                    "Subject": record['subject'],
                    "Teacher": record['teacher'],
                    "Class_Type": record['type'],
                    "Period": f"{record['time_start']} - {record['time_end']}"
                })

            if data:
                df = pd.DataFrame(data)
                df = df.sort_values(['Date', 'Time'])
                report_name = f"detailed_attendance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
                df.to_excel(report_name, index=False)
                print(f"Detailed attendance report exported to: {report_name}")

        except Exception as e:
            print(f"Error exporting report: {e}")

def enhanced_admin_main():
    """Enhanced admin system main loop"""
    system = EnhancedAdminSystem()

    while True:
        print("\n" + "="*60)
        print("ENHANCED ADMIN PANEL - TIMETABLE INTEGRATED ATTENDANCE")
        print("="*60)
        print("1. Register New Student")
        print("2. View All Students") 
        print("3. Train Recognition Model")
        print("4. View Timetable")
        print("5. View Attendance by Subject")
        print("6. Export Detailed Report")
        print("7. Current Subject Info")
        print("8. Exit")
        print("="*60)

        try:
            choice = input("Enter your choice (1-8): ").strip()

            if choice == '1':
                name = input("\nEnter student name: ").strip()
                roll_no = input("Enter roll number: ").strip()
                class_name = input("Enter class (default: 5th Semester): ").strip()
                if not class_name:
                    class_name = "5th Semester"

                if name and roll_no:
                    system.register_student(name, roll_no, class_name)
                else:
                    print("Name and roll number cannot be empty")

            elif choice == '2':
                system.view_students()

            elif choice == '3':
                system.train_model()

            elif choice == '4':
                system.view_timetable()

            elif choice == '5':
                system.view_attendance_by_subject()

            elif choice == '6':
                system.export_detailed_report()

            elif choice == '7':
                current_subject = system.get_current_subject()
                if current_subject:
                    print(f"\nCurrent Subject: {current_subject['subject']}")
                    print(f"Teacher: {current_subject['teacher']}")
                    print(f"Type: {current_subject['type']}")
                    print(f"Time: {current_subject['time_start']} - {current_subject['time_end']}")
                else:
                    print("\nNo class scheduled at this time")

            elif choice == '8':
                print("\nThank you for using Enhanced Admin Panel!")
                break

            else:
                print("\nInvalid choice. Please select 1-8.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    print("Starting Enhanced Admin Panel with Timetable Integration...")
    print("Make sure your camera is connected!")
    enhanced_admin_main()

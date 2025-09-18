import os

def show_main_menu():
    """Display main menu and handle user choice"""
    while True:
        print("\n" + "="*70)
        print("     ENHANCED FACE RECOGNITION ATTENDANCE WITH TIMETABLE")
        print("="*70)
        print()
        print("Please choose your role:")
        print()
        print("1. ADMIN PANEL (Enhanced)")
        print("   - Register students with roll numbers")
        print("   - Train recognition model")
        print("   - View timetable and attendance by subject")
        print("   - Export detailed reports")
        print()
        print("2. USER PANEL (Enhanced)") 
        print("   - Auto-detect current subject from timetable")
        print("   - Mark attendance with subject details")
        print("   - View attendance by subject")
        print()
        print("3. EXIT")
        print()
        print("="*70)

        try:
            choice = input("Enter your choice (1-3): ").strip()

            if choice == '1':
                print("\nLaunching Enhanced Admin Panel...")
                os.system('python admin_system.py')

            elif choice == '2':
                print("\nLaunching Enhanced User Panel...")
                os.system('python user_system.py')

            elif choice == '3':
                print("\nThank you for using Enhanced Attendance System!")
                break

            else:
                print("\nInvalid choice. Please select 1, 2, or 3.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

def check_files():
    """Check if required files exist"""
    required_files = ['admin_system.py', 'user_system.py']
    missing_files = []

    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)

    if missing_files:
        print("Error: Missing required files:")
        for file in missing_files:
            print(f"  - {file}")
        print("\nPlease ensure all system files are in the same directory.")
        return False

    return True

if __name__ == "__main__":
    print("Enhanced Face Recognition Attendance System with Timetable Integration")
    print("Make sure your camera is connected!")

    if check_files():
        show_main_menu()
    else:
        input("\nPress Enter to exit...")

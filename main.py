"""Unit 1: in-memory, menu-driven student record prototype."""
from copy import deepcopy
from validation import (text, integer, number, calculate_average,
                        calculate_grade, attendance_percentage)

def add_student(students, roll, name, department, semester, marks, present, total):
    roll = text(roll, 'roll number').upper()
    if any(student['roll'] == roll for student in students):
        raise ValueError('Duplicate roll number')
    marks = list(marks)
    calculate_average(marks)  # Validate every mark before storing anything.
    attendance_percentage(present, total)
    student = {'roll': roll, 'name': text(name,'name'),
               'department': text(department,'department').upper(),
               'semester': integer(semester,'semester',1,12),
               'marks': marks, 'present': present, 'total': total}
    students.append(student)
    return deepcopy(student)

def search_student(students, roll):
    roll = text(roll,'roll number').upper()
    for student in students:
        if student['roll'] == roll:
            return deepcopy(student)
    return None

def display_records(students, output=print):
    if not students:
        output('No student records.')
    for student in students:
        average = calculate_average(student['marks'])
        attendance = attendance_percentage(student['present'],student['total'])
        attendance_text = 'N/A' if attendance is None else f'{attendance:.1f}%'
        output(f"{student['roll']} | {student['name']} | {student['department']} | "
               f"Sem {student['semester']} | Average {average:.2f} | "
               f"Grade {calculate_grade(average)} | Attendance {attendance_text}")

def main(input_fn=input, output=print):
    students = []  # Unit 1 deliberately has no permanent storage.
    output('STUDENT RECORD SYSTEM — UNIT 1')
    try:
        while True:
            output('1 Add student | 2 Display records | 3 Search | 4 Average/grade | 0 Exit')
            choice = input_fn('Choice: ').strip()
            try:
                if choice == '1':
                    roll = input_fn('Roll number: ')
                    name = input_fn('Name: ')
                    department = input_fn('Department: ')
                    semester = int(input_fn('Semester (1-12): '))
                    marks = [float(value.strip()) for value in input_fn('Marks (comma-separated, 0-100): ').split(',')]
                    present = int(input_fn('Sessions present: '))
                    total = int(input_fn('Total sessions: '))
                    add_student(students,roll,name,department,semester,marks,present,total)
                    output('Student added.')
                elif choice == '2':
                    display_records(students,output)
                elif choice in ('3','4'):
                    student = search_student(students,input_fn('Roll number: '))
                    display_records([student],output) if student else output('Student not found.')
                elif choice == '0':
                    output('Goodbye. In-memory records are now discarded.')
                    return 0
                else:
                    output('Invalid menu choice.')
            except ValueError as error:
                output(f'Invalid input: {error}')
    except (EOFError,KeyboardInterrupt):
        output('\nSession ended. Unsaved in-memory data is discarded.')
        return 0

if __name__ == '__main__':
    raise SystemExit(main())

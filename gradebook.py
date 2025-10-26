from student import Student
from assignment import Assignment, Homework, Exam
from custom_exceptions import InvalidGradeError
import csv

class Gradebook:
    def __init__(self):
        self.students = {}
        self.assignments = {}

    def add_student(self, student):
        """Follow UI pattern - accept Student object"""
        if student.student_id not in self.students:
            self.students[student.student_id] = student

    def add_assignment(self, assignment):
        """Follow UI pattern - accept Assignment object"""
        if assignment.name not in self.assignments:
            self.assignments[assignment.name] = assignment

    def add_grade(self, student_id, assignment_name, grade):
        """Fixed method name to match UI"""
        if not (0 <= grade <= 100):
            raise InvalidGradeError(f"Invalid grade {grade}. Must be between 0 and 100.")

        if student_id not in self.students:
            raise ValueError("Student not found.")

        if assignment_name not in self.assignments:
            raise ValueError("Assignment not found.")

        self.students[student_id].add_grade(assignment_name, grade)

    def compute_final_grade(self, student_id):
        """Method name matching UI"""
        if student_id not in self.students:
            return 0
        student = self.students[student_id]
        return student.calculate_weighted_average(self.assignments)

    def compute_student_gpa(self, student_id):
        """Calculate GPA for a student"""
        if student_id not in self.students:
            return 0.0
        student = self.students[student_id]
        return student.calculate_gpa(self.assignments)

    def compute_student_grade_point_average(self, student_id):
        """Calculate average grade points for a student"""
        if student_id not in self.students:
            return 0.0
        student = self.students[student_id]
        return student.calculate_grade_point_average(self.assignments)

    def get_student_classification(self, student_id):
        """Get classification for a student"""
        if student_id not in self.students:
            return "N/A"
        student = self.students[student_id]
        gpa = student.calculate_gpa(self.assignments)
        return student.get_classification(gpa)

    def class_average(self):
        """Calculate average of all students' final grades"""
        if not self.students:
            return 0
        total = 0
        for student in self.students.values():
            total += self.compute_final_grade(student.student_id)
        return total / len(self.students)


    def export_to_csv(self, filename="gradebook_report.csv"):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            headers = ["Student ID", "Name"] + list(self.assignments.keys()) + ["Final Grade", "GPA", "Grade Points", "Classification"]
            writer.writerow(headers)

            for student in self.students.values():
                row = [student.student_id, student.name]
                for assignment in self.assignments.keys():
                    row.append(student.grades.get(assignment, "N/A"))
                final_grade = self.compute_final_grade(student.student_id)
                gpa = self.compute_student_gpa(student.student_id)
                grade_points = self.compute_student_grade_point_average(student.student_id)
                classification = self.get_student_classification(student.student_id)
                row.append(f"{final_grade:.2f}%")
                row.append(f"{gpa:.2f}")
                row.append(f"{grade_points:.2f}")
                row.append(classification)
                writer.writerow(row)
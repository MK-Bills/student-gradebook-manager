import re

class Student:
    def __init__(self, name, student_id):
        # Validate student ID format 
        if not self.is_valid_student_id(student_id):
            raise ValueError(f"Invalid student ID format: {student_id}. Use letters and numbers (3-10 characters).")
        
        self.student_id = student_id
        self.name = name
        self.grades = {}  # {assignment_name: grade}
        self.grade_points = {}  # {assignment_name: grade_points}

    def is_valid_student_id(self, student_id):
        """Validate student ID using regex - allows letters, numbers, hyphens, underscores"""
        pattern = r'^[A-Za-z0-9_-]{3,10}$'
        return re.match(pattern, student_id) is not None

    def add_grade(self, assignment_name, grade):
        self.grades[assignment_name] = grade
        # Calculate grade points for this assignment
        self.grade_points[assignment_name] = self._percentage_to_grade_points(grade)

    def _percentage_to_grade_points(self, percentage):
        """Convert percentage to grade points using the specified scale"""
        if percentage >= 70: return 5.0    # A
        elif percentage >= 60: return 4.0  # B
        elif percentage >= 50: return 3.0  # C
        elif percentage >= 45: return 2.0  # D
        else: return 0.0                   # F

    def _percentage_to_letter_grade(self, percentage):
        """Convert percentage to letter grade using specified scale"""
        if percentage >= 70: return "A"
        elif percentage >= 60: return "B"
        elif percentage >= 50: return "C"
        elif percentage >= 45: return "D"
        else: return "F"

    def _percentage_to_gpa(self, percentage):
        """Convert percentage to GPA using specified scale"""
        if percentage >= 70: return 4.50  # First Class (4.50-5.00)
        elif percentage >= 60: return 3.50  # Second Class Upper (3.50-4.49)
        elif percentage >= 50: return 2.50  # Second Class Lower (2.50-3.49)
        elif percentage >= 45: return 1.50  # Third Class (1.50-2.49)
        else: return 0.00  # Fail (0.00-1.49)

    def calculate_weighted_average(self, assignments):
        total = 0
        total_weight = 0
        for name, grade in self.grades.items():
            if name in assignments:
                weight = assignments[name].weight
                total += grade * weight
                total_weight += weight
        return total / total_weight if total_weight > 0 else 0

    def calculate_gpa(self, assignments):
        """Calculate GPA based on the weighted average"""
        weighted_avg = self.calculate_weighted_average(assignments)
        return self._percentage_to_gpa(weighted_avg)

    def calculate_grade_point_average(self, assignments):
        """Calculate average grade points across all assignments"""
        if not self.grades:
            return 0.0
            
        total_grade_points = 0
        count = 0
        
        for assignment_name, grade in self.grades.items():
            if assignment_name in assignments:
                total_grade_points += self.grade_points[assignment_name]
                count += 1
        
        return total_grade_points / count if count > 0 else 0.0

    def get_assignment_grade_points(self, assignment_name):
        """Get grade points for a specific assignment"""
        return self.grade_points.get(assignment_name, 0.0)

    def get_assignment_letter_grade(self, assignment_name):
        """Get letter grade for a specific assignment"""
        grade = self.grades.get(assignment_name, 0)
        return self._percentage_to_letter_grade(grade)

    def get_classification(self, gpa):
        """Get classification based on GPA"""
        if gpa >= 4.50: return "First Class"
        elif gpa >= 3.50: return "Second Class Upper"
        elif gpa >= 2.50: return "Second Class Lower"
        elif gpa >= 1.50: return "Third Class"
        else: return "Fail"

    def __str__(self):
        return f"{self.name} ({self.student_id})"
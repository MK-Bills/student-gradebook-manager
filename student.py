import re

class Student:
    def __init__(self, name, student_id):
        # Validate student ID format (letters/numbers, 3-10 chars)
        if not self.is_valid_student_id(student_id):
            raise ValueError(f"Invalid student ID format: {student_id}. Use letters and numbers (3-10 characters).")
        
        self.student_id = student_id
        self.name = name
        self.grades = {}  # {assignment_name: grade}

    def is_valid_student_id(self, student_id):
        """Validate student ID using regex - allows letters, numbers, hyphens, underscores"""
        pattern = r'^[A-Za-z0-9_-]{3,10}$'
        return re.match(pattern, student_id) is not None

    def add_grade(self, assignment_name, grade):
        self.grades[assignment_name] = grade

    def _percentage_to_letter_grade(self, percentage):
        """Convert percentage to letter grade using specified scale"""
        if percentage >= 70: return "A"
        elif percentage >= 60: return "B"
        elif percentage >= 50: return "C"
        elif percentage >= 45: return "D"
        else: return "F"

    def _percentage_to_gpa(self, percentage):
        """Convert percentage to GPA using PROPORTIONAL calculation within ranges"""
        if percentage >= 70: 
            # A range: 70-100% maps to 4.50-5.00 GPA
            return 4.50 + ((percentage - 70) / 30) * 0.50
            
        elif percentage >= 60: 
            # B range: 60-69% maps to 3.50-4.49 GPA
            return 3.50 + ((percentage - 60) / 10) * 0.99
            
        elif percentage >= 50: 
            # C range: 50-59% maps to 2.50-3.49 GPA
            return 2.50 + ((percentage - 50) / 10) * 0.99
            
        elif percentage >= 45: 
            # D range: 45-49% maps to 1.50-2.49 GPA
            return 1.50 + ((percentage - 45) / 5) * 0.99
            
        else: 
            # F range: 0-44% maps to 0.00-1.49 GPA
            return (percentage / 45) * 1.49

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

    def get_classification(self, gpa):
        """Get classification based on GPA"""
        if gpa >= 4.50: return "First Class"
        elif gpa >= 3.50: return "Second Class Upper"
        elif gpa >= 2.50: return "Second Class Lower"
        elif gpa >= 1.50: return "Third Class"
        else: return "Fail"

    def __str__(self):
        return f"{self.name} ({self.student_id})"
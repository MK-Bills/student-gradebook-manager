# Student Gradebook Manager

A comprehensive desktop application for managing student grades, assignments, and academic records with professional reporting capabilities.

##  Features

### Core Functionality
- **Student Management**: Add, view, and manage student records with ID validation
- **Assignment Management**: Create different assignment types (Homework/Exam) with customizable weights
- **Grade Recording**: Enter grades with automatic validation (0-100 range)
- **Weighted Averages**: Automatic calculation of final grades based on assignment weights
- **GPA Calculation**: Custom 5.0 scale GPA system with classification
- **CSV Export**: Generate comprehensive grade reports

### Technical Features
- **Object-Oriented Design**: Clean class architecture with inheritance
- **Custom Exceptions**: Professional error handling for invalid grades
- **Regex Validation**: Student ID format validation
- **Tkinter GUI**: Professional tab-based interface
- **Role-Based Access**: Teacher vs Viewer modes

##  Grading System

### Custom GPA Scale
| Percentage | Letter Grade | GPA Range | Classification |
|------------|--------------|-----------|----------------|
| 70-100%    | A            | 4.50-5.00 | First Class    |
| 60-69%     | B            | 3.50-4.49 | Second Class Upper |
| 50-59%     | C            | 2.50-3.49 | Second Class Lower |
| 45-49%     | D            | 1.50-2.49 | Third Class    |
| 0-44%      | F            | 0.00-1.49 | Fail           |

##  Installation

### Prerequisites
- Python 3.6 or higher
- Tkinter (usually included with Python)

### Setup Instructions
1. **Clone the repository**
   ```bash
   git clone https://github.com/MK-Bills/student-gradebook-manager.git
   cd student-gradebook-manager
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Run the application**
   ```bash
   python main.py
   ```

##  Project Structure

```
student-gradebook-manager/
├── main.py                 # Application entry point
├── ui.py                   # Tkinter user interface
├── gradebook.py            # Main controller class
├── student.py              # Student data and calculations
├── assignment.py           # Assignment types with inheritance
├── custom_exceptions.py    # Custom exception classes
```

##  Usage

### Getting Started
1. Launch the application: `python main.py`
2. Select "Teacher" role for full access
3. Follow the tab sequence:
   - **Students Tab**: Add students with valid IDs
   - **Assignments Tab**: Create assignments with weights
   - **Grades Tab**: Record student grades
   - **Summary Tab**: View performance reports
   - **Tools Tab**: Advanced features (grade curving, statistics)

### Sample Workflow
1. Add students: Name + Student ID (e.g., "John Doe", "S001")
2. Create assignments: Title + Weight (e.g., "Midterm Exam", 0.4)
3. Enter grades: Select student, assignment, enter grade (0-100)
4. View summary: See calculated grades, GPA, and classification
5. Export data: Generate CSV reports for record-keeping

##  Technical Details

### Class Architecture
- **Student**: Manages student data and grade calculations
- **Assignment**: Base class for assignment properties
- **Homework/Exam**: Inherited classes with specialized attributes
- **Gradebook**: Main controller coordinating all operations
- **GradebookUI**: Tkinter-based user interface

### Key Algorithms
- **Weighted Average**: `Σ(grade × weight) / Σ(weights)`
- **Proportional GPA**: Linear mapping within grade ranges
- **Data Validation**: Regex for IDs, range checks for grades

##  Example Output

```
STUDENT PERFORMANCE SUMMARY
======================================================================

Student: John Doe (S001)
   Final Grade: 78.50% (A)
   GPA: 4.64
   Classification: First Class
   Assignment Grades:
     - Math Homework: 85.0%
     - Midterm Exam: 72.0%
--------------------------------------------------

CLASS SUMMARY
==================================================
Class Average: 76.30%
Total Students: 25
```

##  Learning Objectives Demonstrated

- **Object-Oriented Programming**: Class design and inheritance
- **GUI Development**: Professional Tkinter interface
- **Data Validation**: Custom exceptions and regex
- **File Operations**: CSV export functionality
- **Software Architecture**: MVC pattern implementation

##  Contributing

This project was developed as an academic demonstration of software engineering principles including object-oriented design, user interface development, and data management.

##  License

This project is for educational purposes as part of academic coursework.

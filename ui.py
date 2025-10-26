import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
from gradebook import Gradebook
from student import Student
from assignment import Homework, Exam

class GradebookUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Student Gradebook Manager")
        self.master.geometry("1100x750")
        
        # Professional color scheme
        self.colors = {
            "primary": "#2C3E50",
            "secondary": "#34495E", 
            "accent": "#3498DB",
            "success": "#27AE60",
            "warning": "#E74C3C",
            "background": "#ECF0F1",
            "text": "#2C3E50",
            "teacher": "#8E44AD",
            "viewer": "#16A085"
        }
        
        self.master.configure(bg=self.colors["background"])
        self.style = ttk.Style()
        self.style.configure("TNotebook", background=self.colors["background"])
        self.style.configure("TNotebook.Tab", font=("Arial", 10, "bold"))

        self.gradebook = Gradebook()
        self.current_role = "teacher"  # Default role

        # --- Role Selection Frame ---
        self.role_frame = tk.Frame(master, bg=self.colors["primary"], pady=5)
        self.role_frame.pack(fill="x")
        
        tk.Label(self.role_frame, text="Role:", font=("Arial", 11, "bold"),
                bg=self.colors["primary"], fg="white").pack(side="left", padx=10)
        
        self.role_var = tk.StringVar(value="teacher")
        teacher_btn = tk.Radiobutton(self.role_frame, text="Teacher", variable=self.role_var,
                                   value="teacher", command=self.change_role,
                                   bg=self.colors["primary"], fg="white", selectcolor=self.colors["teacher"])
        teacher_btn.pack(side="left", padx=10)
        
        viewer_btn = tk.Radiobutton(self.role_frame, text="Viewer", variable=self.role_var,
                                  value="viewer", command=self.change_role,
                                  bg=self.colors["primary"], fg="white", selectcolor=self.colors["viewer"])
        viewer_btn.pack(side="left", padx=10)

        # --- Title ---
        title_frame = tk.Frame(master, bg=self.colors["primary"])
        title_frame.pack(fill="x", pady=(0, 10))
        
        tk.Label(title_frame, text="Student Gradebook Manager", 
                 font=("Arial", 20, "bold"), bg=self.colors["primary"], 
                 fg="white", pady=15).pack()

        # --- Tabs ---
        self.tabs = ttk.Notebook(master)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.student_tab = ttk.Frame(self.tabs)
        self.assignment_tab = ttk.Frame(self.tabs)
        self.grade_tab = ttk.Frame(self.tabs)
        self.summary_tab = ttk.Frame(self.tabs)
        self.tools_tab = ttk.Frame(self.tabs)

        self.tabs.add(self.student_tab, text="Students")
        self.tabs.add(self.assignment_tab, text="Assignments") 
        self.tabs.add(self.grade_tab, text="Grades")
        self.tabs.add(self.summary_tab, text="Summary")
        self.tabs.add(self.tools_tab, text="Tools")

        self.build_student_tab()
        self.build_assignment_tab()
        self.build_grade_tab()
        self.build_summary_tab()
        self.build_tools_tab()

    def change_role(self):
        """Switch between teacher and viewer roles"""
        self.current_role = self.role_var.get()
        self.update_ui_for_role()

    def update_ui_for_role(self):
        """Update UI elements based on current role"""
        if self.current_role == "viewer":
            # Disable editing features for viewer
            self.tabs.tab(0, state="disabled")  # Students tab
            self.tabs.tab(1, state="disabled")  # Assignments tab
            self.tabs.tab(2, state="disabled")  # Grades tab
            self.tabs.tab(4, state="disabled")  # Tools tab
            self.tabs.select(3)  # Switch to summary tab
        else:
            # Enable all features for teacher
            for i in range(5):
                self.tabs.tab(i, state="normal")

    # ---------------- Students Tab ----------------
    def build_student_tab(self):
        frame = self.student_tab
        frame.configure(style="TFrame")
        
        # Header
        header = tk.Frame(frame, bg=self.colors["secondary"], pady=10)
        header.pack(fill="x", padx=20, pady=10)
        tk.Label(header, text="Student Management", font=("Arial", 16, "bold"), 
                bg=self.colors["secondary"], fg="white").pack()

        # Add Student Form
        form_frame = tk.Frame(frame, bg=self.colors["background"], pady=10)
        form_frame.pack(fill="x", padx=20)
        
        tk.Label(form_frame, text="Add New Student:", font=("Arial", 12, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        form = tk.Frame(form_frame, bg=self.colors["background"])
        form.pack(fill="x", pady=10)
        
        tk.Label(form, text="Student Name:", font=("Arial", 11), 
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=0, column=0, sticky="w", pady=5)
        tk.Label(form, text="Student ID:", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=1, column=0, sticky="w", pady=5)

        self.name_entry = tk.Entry(form, font=("Arial", 11), width=30)
        self.id_entry = tk.Entry(form, font=("Arial", 11), width=30)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5)
        self.id_entry.grid(row=1, column=1, padx=10, pady=5)

        add_btn = tk.Button(form, text="Add Student", font=("Arial", 11, "bold"),
                           bg=self.colors["success"], fg="white", padx=20,
                           command=self.add_student)
        add_btn.grid(row=2, column=0, columnspan=2, pady=15)

        # Student Table
        table_frame = tk.Frame(frame, bg=self.colors["background"])
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        tk.Label(table_frame, text="Current Students", font=("Arial", 14, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        self.student_table = ttk.Treeview(table_frame, columns=("ID", "Name"), show="headings", height=12)
        self.student_table.heading("ID", text="Student ID")
        self.student_table.heading("Name", text="Full Name")
        self.student_table.column("ID", width=150)
        self.student_table.column("Name", width=300)
        self.student_table.pack(fill="both", expand=True, pady=10)

    def add_student(self):
        name = self.name_entry.get().strip()
        sid = self.id_entry.get().strip()
        
        if not name or not sid:
            messagebox.showerror("Error", "Please fill in all fields.", icon="error")
            return
        
        try:
            student = Student(name, sid)
            self.gradebook.add_student(student)
            self.student_table.insert("", "end", values=(sid, name))
            self.name_entry.delete(0, "end")
            self.id_entry.delete(0, "end")
            messagebox.showinfo("Success", f"Student {name} added successfully!", icon="info")
        except ValueError as e:
            messagebox.showerror("Error", str(e), icon="error")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student: {str(e)}", icon="error")

    # ---------------- Assignments Tab ----------------
    def build_assignment_tab(self):
        frame = self.assignment_tab
        frame.configure(style="TFrame")
        
        # Header
        header = tk.Frame(frame, bg=self.colors["secondary"], pady=10)
        header.pack(fill="x", padx=20, pady=10)
        tk.Label(header, text="Add New Assignment", font=("Arial", 16, "bold"), 
                bg=self.colors["secondary"], fg="white").pack()

        # Form
        form = tk.Frame(frame, bg=self.colors["background"], pady=20)
        form.pack(fill="x", padx=20)
        
        # Assignment type selection
        tk.Label(form, text="Assignment Type:", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=0, column=0, sticky="w", pady=5)
        
        self.assignment_type = tk.StringVar(value="homework")
        type_frame = tk.Frame(form, bg=self.colors["background"])
        type_frame.grid(row=0, column=1, sticky="w", pady=5)
        
        tk.Radiobutton(type_frame, text="Homework", variable=self.assignment_type, 
                      value="homework", bg=self.colors["background"]).pack(side="left")
        tk.Radiobutton(type_frame, text="Exam", variable=self.assignment_type,
                      value="exam", bg=self.colors["background"]).pack(side="left", padx=(20,0))

        # Common fields
        tk.Label(form, text="Assignment Title:", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=1, column=0, sticky="w", pady=5)
        tk.Label(form, text="Weight (0-1):", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=2, column=0, sticky="w", pady=5)

        self.title_entry = tk.Entry(form, font=("Arial", 11), width=30)
        self.weight_entry = tk.Entry(form, font=("Arial", 11), width=30)
        self.title_entry.grid(row=1, column=1, padx=10, pady=5)
        self.weight_entry.grid(row=2, column=1, padx=10, pady=5)

        # Dynamic fields frame
        self.dynamic_fields = tk.Frame(form, bg=self.colors["background"])
        self.dynamic_fields.grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)
        self.update_assignment_fields()

        # Bind type change to update fields
        self.assignment_type.trace('w', self.on_assignment_type_change)

        add_btn = tk.Button(form, text="Add Assignment", font=("Arial", 11, "bold"),
                           bg=self.colors["accent"], fg="white", padx=20,
                           command=self.add_assignment)
        add_btn.grid(row=4, column=0, columnspan=2, pady=15)

        # Assignment Table
        table_frame = tk.Frame(frame, bg=self.colors["background"])
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        tk.Label(table_frame, text="Current Assignments", font=("Arial", 14, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        self.assignment_table = ttk.Treeview(table_frame, columns=("Type", "Title", "Weight", "Details"), show="headings", height=12)
        self.assignment_table.heading("Type", text="Type")
        self.assignment_table.heading("Title", text="Title")
        self.assignment_table.heading("Weight", text="Weight")
        self.assignment_table.heading("Details", text="Details")
        self.assignment_table.column("Type", width=100)
        self.assignment_table.column("Title", width=200)
        self.assignment_table.column("Weight", width=80)
        self.assignment_table.column("Details", width=200)
        self.assignment_table.pack(fill="both", expand=True, pady=10)

    def on_assignment_type_change(self, *args):
        self.update_assignment_fields()

    def update_assignment_fields(self):
        # Clear dynamic fields
        for widget in self.dynamic_fields.winfo_children():
            widget.destroy()

        if self.assignment_type.get() == "homework":
            tk.Label(self.dynamic_fields, text="Due Date:", font=("Arial", 11),
                    bg=self.colors["background"], fg=self.colors["text"]).grid(row=0, column=0, sticky="w", pady=5)
            self.due_date_entry = tk.Entry(self.dynamic_fields, font=("Arial", 11), width=30)
            self.due_date_entry.grid(row=0, column=1, padx=10, pady=5)
        else:  # exam
            tk.Label(self.dynamic_fields, text="Time Limit (minutes):", font=("Arial", 11),
                    bg=self.colors["background"], fg=self.colors["text"]).grid(row=0, column=0, sticky="w", pady=5)
            self.time_limit_entry = tk.Entry(self.dynamic_fields, font=("Arial", 11), width=30)
            self.time_limit_entry.grid(row=0, column=1, padx=10, pady=5)

    def add_assignment(self):
        title = self.title_entry.get().strip()
        try:
            weight = float(self.weight_entry.get())
            if weight <= 0 or weight > 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Weight must be a number between 0 and 1.", icon="error")
            return

        assignment_type = self.assignment_type.get()
        
        try:
            if assignment_type == "homework":
                due_date = self.due_date_entry.get().strip()
                assignment = Homework(title, weight, due_date)
            else:  # exam
                time_limit = int(self.time_limit_entry.get().strip())
                assignment = Exam(title, weight, time_limit)
            
            self.gradebook.add_assignment(assignment)
            
            # Add to table with appropriate details
            details = f"Due: {due_date}" if assignment_type == "homework" else f"Time: {time_limit}min"
            self.assignment_table.insert("", "end", values=(
                assignment_type.title(), title, weight, details
            ))
            
            # Clear form
            self.title_entry.delete(0, "end")
            self.weight_entry.delete(0, "end")
            if assignment_type == "homework":
                self.due_date_entry.delete(0, "end")
            else:
                self.time_limit_entry.delete(0, "end")
                
            messagebox.showinfo("Success", f"{assignment_type.title()} '{title}' added successfully!", icon="info")
            
        except ValueError as e:
            messagebox.showerror("Error", "Please check your input values.", icon="error")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add assignment: {str(e)}", icon="error")

    # ---------------- Grades Tab ----------------
    def build_grade_tab(self):
        frame = self.grade_tab
        frame.configure(style="TFrame")
        
        # Header
        header = tk.Frame(frame, bg=self.colors["secondary"], pady=10)
        header.pack(fill="x", padx=20, pady=10)
        tk.Label(header, text="Record Student Grades", font=("Arial", 16, "bold"), 
                bg=self.colors["secondary"], fg="white").pack()

        # Form
        form = tk.Frame(frame, bg=self.colors["background"], pady=20)
        form.pack(fill="x", padx=20)
        
        tk.Label(form, text="Student ID:", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=0, column=0, sticky="w", pady=8)
        tk.Label(form, text="Assignment Title:", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=1, column=0, sticky="w", pady=8)
        tk.Label(form, text="Grade (0-100):", font=("Arial", 11),
                bg=self.colors["background"], fg=self.colors["text"]).grid(row=2, column=0, sticky="w", pady=8)

        self.grade_sid = tk.Entry(form, font=("Arial", 11), width=30)
        self.grade_assignment = tk.Entry(form, font=("Arial", 11), width=30)
        self.grade_value = tk.Entry(form, font=("Arial", 11), width=30)

        self.grade_sid.grid(row=0, column=1, padx=10, pady=8)
        self.grade_assignment.grid(row=1, column=1, padx=10, pady=8)
        self.grade_value.grid(row=2, column=1, padx=10, pady=8)

        add_btn = tk.Button(form, text="Save Grade", font=("Arial", 11, "bold"),
                           bg=self.colors["success"], fg="white", padx=20,
                           command=self.add_grade)
        add_btn.grid(row=3, column=0, columnspan=2, pady=20)

    def add_grade(self):
        sid = self.grade_sid.get().strip()
        assignment_title = self.grade_assignment.get().strip()
        try:
            grade_value = float(self.grade_value.get())
            if not (0 <= grade_value <= 100):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Grade must be a number between 0 and 100.", icon="error")
            return
        
        try:
            self.gradebook.add_grade(sid, assignment_title, grade_value)
            messagebox.showinfo("Success", f"Grade {grade_value} recorded for {sid} on {assignment_title}!", icon="info")
            self.grade_sid.delete(0, "end")
            self.grade_assignment.delete(0, "end")
            self.grade_value.delete(0, "end")
        except Exception as e:
            messagebox.showerror("Error", str(e), icon="error")

    # ---------------- Summary Tab ----------------
    def build_summary_tab(self):
        frame = self.summary_tab
        frame.configure(style="TFrame")
        
        # Header
        header = tk.Frame(frame, bg=self.colors["secondary"], pady=10)
        header.pack(fill="x", padx=20, pady=10)
        tk.Label(header, text="Student Summary & Reports", font=("Arial", 16, "bold"), 
                bg=self.colors["secondary"], fg="white").pack()

        # Summary Box
        summary_container = tk.Frame(frame, bg=self.colors["background"])
        summary_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        tk.Label(summary_container, text="Individual Student Performance", font=("Arial", 14, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        self.summary_box = tk.Text(summary_container, width=80, height=20, font=("Arial", 11),
                                  bg="white", fg=self.colors["text"], relief="solid", bd=1)
        self.summary_box.pack(fill="both", expand=True, pady=10)

        # Buttons
        btn_frame = tk.Frame(frame, bg=self.colors["background"], pady=10)
        btn_frame.pack(fill="x", padx=20)
        
        tk.Button(btn_frame, text="Generate Summary", font=("Arial", 11, "bold"),
                 bg=self.colors["accent"], fg="white", padx=20,
                 command=self.show_summary).pack(side="left", padx=5)
        
        tk.Button(btn_frame, text="Export CSV Report", font=("Arial", 11, "bold"),
                 bg=self.colors["success"], fg="white", padx=20,
                 command=self.export_csv).pack(side="left", padx=5)

    def show_summary(self):
        self.summary_box.delete("1.0", "end")
        
        if not self.gradebook.students:
            self.summary_box.insert("1.0", "No students in gradebook.")
            return
            
        lines = ["STUDENT PERFORMANCE SUMMARY\n" + "="*70 + "\n"]
        
        # Individual student performance
        for student in self.gradebook.students.values():
            final_grade = self.gradebook.compute_final_grade(student.student_id)
            gpa = self.gradebook.compute_student_gpa(student.student_id)
            grade_points_avg = self.gradebook.compute_student_grade_point_average(student.student_id)
            classification = self.gradebook.get_student_classification(student.student_id)
            
            # Get letter grade
            letter_grade = self._percentage_to_letter_grade(final_grade)
            
            lines.append(f"Student: {student.name} ({student.student_id})")
            lines.append(f"   Final Grade: {final_grade:.2f}% ({letter_grade})")
            lines.append(f"   GPA: {gpa:.2f}")
            lines.append(f"   Average Grade Points: {grade_points_avg:.2f}")
            lines.append(f"   Classification: {classification}")
            
            # Show individual assignment grades with letter grades AND GRADE POINTS
            if student.grades:
                lines.append("   Assignment Grades:")
                for assignment, grade in student.grades.items():
                    assignment_letter = student.get_assignment_letter_grade(assignment)
                    grade_points = student.get_assignment_grade_points(assignment)
                    lines.append(f"     - {assignment}: {grade}% ({assignment_letter}) - {grade_points:.1f} grade points")
            lines.append("-" * 50 + "\n")
        
        # CLASS AVERAGES
        if len(self.gradebook.students) > 0:
            # Calculate class averages
            final_grades = [self.gradebook.compute_final_grade(sid) for sid in self.gradebook.students.keys()]
            class_avg_grade = sum(final_grades) / len(final_grades)
           
            
            lines.append("CLASS SUMMARY")
            lines.append("="*50)
            lines.append(f"Class Average: {class_avg_grade:.2f}%")
            lines.append(f"Total Students: {len(self.gradebook.students)}")
        
        self.summary_box.insert("1.0", "\n".join(lines))

    def _percentage_to_letter_grade(self, percentage):
        """Convert percentage to letter grade using specified scale"""
        if percentage >= 70: return "A"
        elif percentage >= 60: return "B"
        elif percentage >= 50: return "C"
        elif percentage >= 45: return "D"
        else: return "F"

    def export_csv(self):
        file = filedialog.asksaveasfilename(
            defaultextension=".csv", 
            filetypes=[("CSV Files", "*.csv")],
            title="Export Gradebook Report"
        )
        if not file:
            return
        
        try:
            self.gradebook.export_to_csv(file)
            messagebox.showinfo("Export Successful", f"Report successfully exported to:\n{file}", icon="info")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export report: {str(e)}", icon="error")

    # ---------------- Tools Tab ----------------
    def build_tools_tab(self):
        frame = self.tools_tab
        frame.configure(style="TFrame")
        
        # Header
        header = tk.Frame(frame, bg=self.colors["secondary"], pady=10)
        header.pack(fill="x", padx=20, pady=10)
        tk.Label(header, text="Grade Tools", font=("Arial", 16, "bold"), 
                bg=self.colors["secondary"], fg="white").pack()

        # Grade Curving Section
        curve_frame = tk.Frame(frame, bg=self.colors["background"], pady=20)
        curve_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(curve_frame, text="Grade Curving Tool", font=("Arial", 14, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        curve_form = tk.Frame(curve_frame, bg=self.colors["background"])
        curve_form.pack(fill="x", pady=10)
        
        tk.Label(curve_form, text="Assignment:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=5)
        tk.Label(curve_form, text="Curve Amount (%):", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=5)
        
        # Update assignment combobox with current assignments
        self.curve_assignment = ttk.Combobox(curve_form, font=("Arial", 11), width=25)
        self.curve_assignment['values'] = list(self.gradebook.assignments.keys())
        self.curve_assignment.grid(row=0, column=1, padx=10, pady=5)
        
        self.curve_amount = tk.Entry(curve_form, font=("Arial", 11), width=25)
        self.curve_amount.grid(row=1, column=1, padx=10, pady=5)
        
        curve_btn = tk.Button(curve_form, text="Apply Curve", font=("Arial", 11, "bold"),
                             bg=self.colors["warning"], fg="white", padx=20,
                             command=self.apply_grade_curve)
        curve_btn.grid(row=2, column=0, columnspan=2, pady=15)

        # Statistics Section
        stats_frame = tk.Frame(frame, bg=self.colors["background"], pady=20)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(stats_frame, text="Performance Distribution", font=("Arial", 14, "bold"),
                bg=self.colors["background"], fg=self.colors["text"]).pack(anchor="w")
        
        self.stats_text = tk.Text(stats_frame, width=80, height=10, font=("Arial", 10),
                                 bg="white", fg=self.colors["text"], relief="solid", bd=1)
        self.stats_text.pack(fill="both", expand=True, pady=10)
        
        stats_btn = tk.Button(stats_frame, text="Generate Distribution", font=("Arial", 11),
                             bg=self.colors["accent"], fg="white",
                             command=self.generate_statistics)
        stats_btn.pack(anchor="e", pady=5)

    def apply_grade_curve(self):
        """Apply a grade curve to all students for a specific assignment"""
        assignment_name = self.curve_assignment.get().strip()
        try:
            curve_amount = float(self.curve_amount.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid curve amount.", icon="error")
            return
            
        if not assignment_name:
            messagebox.showerror("Error", "Please select an assignment.", icon="error")
            return
            
        try:
            curved_count = 0
            for student in self.gradebook.students.values():
                if assignment_name in student.grades:
                    new_grade = min(100, student.grades[assignment_name] + curve_amount)
                    student.grades[assignment_name] = new_grade
                    # Update grade points as well
                    student.add_grade(assignment_name, new_grade)  # This will recalculate grade points
                    curved_count += 1
                    
            messagebox.showinfo("Curve Applied", 
                              f"Applied {curve_amount}% curve to {curved_count} students for {assignment_name}!", 
                              icon="info")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply curve: {str(e)}", icon="error")

    def generate_statistics(self):
        """Generate student performance distribution"""
        self.stats_text.delete("1.0", "end")
        
        if not self.gradebook.students:
            self.stats_text.insert("1.0", "No students in gradebook.")
            return
            
        stats = []
        stats.append("STUDENT PERFORMANCE DISTRIBUTION")
        stats.append("=" * 50)
        
        stats.append(f"Total Students: {len(self.gradebook.students)}")
        stats.append(f"Total Assignments: {len(self.gradebook.assignments)}")
        stats.append("")
        
        # Classification distribution
        stats.append("Classification Distribution:")
        classifications = {"First Class": 0, "Second Class Upper": 0, "Second Class Lower": 0, "Third Class": 0, "Fail": 0}
        
        for student in self.gradebook.students.values():
            classification = self.gradebook.get_student_classification(student.student_id)
            classifications[classification] += 1
                
        for classification, count in classifications.items():
            percentage = (count / len(self.gradebook.students)) * 100
            stats.append(f"  {classification}: {count} students ({percentage:.1f}%)")
        
        self.stats_text.insert("1.0", "\n".join(stats))


if __name__ == "__main__":
    root = tk.Tk()
    app = GradebookUI(root)
    root.mainloop()
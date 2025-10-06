import tkinter as tk
from tkinter import ttk

# Pastel yellow background color test
PASTEL_YELLOW = "#fff9db"
GREEN = "#009944"
BLACK = "#000000"
GREY = "#8a8a8a"

def calculate_grade(mark):
    mark = int(mark)
    if mark >= 80:
        return 'A'
    elif mark >= 60:
        return 'B'
    elif mark >= 40:
        return 'C'
    else:
        return 'F'

def submit():
    first = first_name_entry.get().strip()
    last = last_name_entry.get().strip()
    subject = subject_entry.get().strip()
    mark = mark_entry.get().strip()
    
    if not mark.isdigit():
        grade_label.config(text="Invalid", fg="red")
        return
    
    grade = calculate_grade(mark)
    grade_label.config(text=grade, fg=GREEN)
    
    # Insert into table
    tree.insert('', 'end', values=(first, last, subject, mark, grade))
    
    # Clear entries
    first_name_entry.delete(0, tk.END)
    last_name_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    mark_entry.delete(0, tk.END)

# Main window
window = tk.Tk()
window.title("SIMPLE GRADING SYSTEM")
window.geometry("1000x1000")
window.config(bg=PASTEL_YELLOW)

# Title
title_label = tk.Label(window, text="Enter Student Grade:", font=('Arial', 16, 'bold'), bg=PASTEL_YELLOW)
title_label.pack(pady=(50, 30))

# Input frame
input_frame = tk.Frame(window, bg=PASTEL_YELLOW)
input_frame.pack(pady=10)

# Label styling function to match the image
def styled_label(parent, text):
    return tk.Label(parent, text=text, font=('Arial', 10, 'bold'), bg='white', relief='solid', bd=1, padx=10, pady=5)

def styled_entry(parent):
    return tk.Entry(parent, font=('Arial', 10), relief='solid', bd=1, width=30, justify='center')

# First Name
first_name_label = styled_label(input_frame, "First Name:")
first_name_label.grid(row=0, column=0, padx=(0, 10), pady=5)
first_name_entry = styled_entry(input_frame)
first_name_entry.grid(row=0, column=1, pady=5)

# Last Name
last_name_label = styled_label(input_frame, "Last Name:")
last_name_label.grid(row=1, column=0, padx=(0, 10), pady=5)
last_name_entry = styled_entry(input_frame)
last_name_entry.grid(row=1, column=1, pady=5)

# Subject
subject_label = styled_label(input_frame, "Subject:")
subject_label.grid(row=2, column=0, padx=(0, 10), pady=5)
subject_entry = styled_entry(input_frame)
subject_entry.grid(row=2, column=1, pady=5)

# Mark (%)
mark_label = styled_label(input_frame, "Mark (%):")
mark_label.grid(row=3, column=0, padx=(0, 10), pady=5)
mark_entry = styled_entry(input_frame)
mark_entry.grid(row=3, column=1, pady=5)

# Grade and Submit Frame
bottom_frame = tk.Frame(window, bg=PASTEL_YELLOW)
bottom_frame.pack(pady=40)

grade_text_label = tk.Label(bottom_frame, text="GRADE", font=('Arial', 12, 'bold'), fg=GREEN, bg='white',
                            relief='solid', bd=1, padx=20, pady=7)
grade_text_label.grid(row=0, column=0, padx=(0, 10))

grade_label = tk.Label(bottom_frame, text="", font=('Arial', 14, 'bold'), fg=GREEN, bg=PASTEL_YELLOW)
grade_label.grid(row=0, column=1, padx=10)

submit_button = tk.Button(bottom_frame, text="SUBMIT", font=('Arial', 10, 'bold'), width=10, bd=1, relief='solid',
                          bg='white', command=submit)
submit_button.grid(row=0, column=2, padx=50)

# Table frame with border
table_outer_frame = tk.Frame(window, bg=PASTEL_YELLOW)
table_outer_frame.pack(pady=30, padx=20)

table_frame = tk.Frame(table_outer_frame, bg='white', relief='solid', bd=1)
table_frame.pack()

columns = ('First Name', 'Last Name', 'Subject', 'Mark (%)', 'Grade')

tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=4)

style = ttk.Style()
style.theme_use('default')

# Configure Treeview colors to match pastel yellow theme
style.configure("Treeview",
                background="white",
                foreground="black",
                rowheight=25,
                fieldbackground="white",
                font=('Arial', 10))
style.map('Treeview', background=[('selected', PASTEL_YELLOW)])

# Define columns heading and widths
tree.heading('First Name', text='First Name')
tree.heading('Last Name', text='Last Name')
tree.heading('Subject', text='Subject')
tree.heading('Mark (%)', text='Mark (%)')
tree.heading('Grade', text='Grade')

tree.column('First Name', width=150, anchor='center')
tree.column('Last Name', width=150, anchor='center')
tree.column('Subject', width=150, anchor='center')
tree.column('Mark (%)', width=150, anchor='center')
tree.column('Grade', width=100, anchor='center')

tree.pack()

window.mainloop()

import tkinter as tk


root = tk.Tk()
root.title("Registration Form")
root.configure(bg="light blue")


title_label = tk.Label(root, text="Form", font=("TkDefaultFont", 16, "bold"), bg="light blue")
title_label.grid(row=0, column=0, columnspan=2, pady=10)


name_label = tk.Label(root, text="Name", bg="light blue")
name_label.grid(row=1, column=0, sticky="e", padx=10, pady=5)
name_entry = tk.Entry(root)
name_entry.grid(row=1, column=1, padx=10, pady=5)


course_label = tk.Label(root, text="Course", bg="light blue")
course_label.grid(row=2, column=0, sticky="e", padx=10, pady=5)
course_entry = tk.Entry(root)
course_entry.grid(row=2, column=1, padx=10, pady=5)


semester_label = tk.Label(root, text="Semester", bg="light blue")
semester_label.grid(row=3, column=0, sticky="e", padx=10, pady=5)
semester_entry = tk.Entry(root)
semester_entry.grid(row=3, column=1, padx=10, pady=5)


form_no_label = tk.Label(root, text="Form No.", bg="light blue")
form_no_label.grid(row=4, column=0, sticky="e", padx=10, pady=5)
form_no_entry = tk.Entry(root)
form_no_entry.grid(row=4, column=1, padx=10, pady=5)


contact_label = tk.Label(root, text="Contact No.", bg="light blue")
contact_label.grid(row=5, column=0, sticky="e", padx=10, pady=5)
contact_entry = tk.Entry(root)
contact_entry.grid(row=5, column=1, padx=10, pady=5)


email_label = tk.Label(root, text="Email ID", bg="light blue")
email_label.grid(row=6, column=0, sticky="e", padx=10, pady=5)
email_entry = tk.Entry(root)
email_entry.grid(row=6, column=1, padx=10, pady=5)


address_label = tk.Label(root, text="Address", bg="light blue")
address_label.grid(row=7, column=0, sticky="e", padx=10, pady=5)
address_entry = tk.Entry(root)
address_entry.grid(row=7, column=1, padx=10, pady=5)


def submit():
    print("Form submitted.")
    print("Name:", name_entry.get())
    print("Course:", course_entry.get())
    print("Semester:", semester_entry.get())
    print("Form No.:", form_no_entry.get())
    print("Contact No.:", contact_entry.get())
    print("Email ID:", email_entry.get())
    print("Address:", address_entry.get())

submit_button = tk.Button(root, text="SUBMIT", bg="red", fg="white", command=submit)
submit_button.grid(row=8, column=0, columnspan=2, pady=15)


root.mainloop()
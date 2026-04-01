import tkinter as tk
from tkinter import messagebox, filedialog
import mysql.connector
from mysql.connector import Error
from datetime import datetime

# Global variable for dark mode toggle
dark_mode = False

# Drag-and-Drop variables
dragging = False
dragging_index = None

# MySQL Database Connection
def connect_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",        # Update if different
            password="",        # Update with your password
            database="todo_db",
            port=3306            # Update if different
        )
        if connection.is_connected():
            return connection
    except Error as e:
        messagebox.showerror("Database Connection Error", f"Error: {e}")
        return None

def create_db():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS tasks
                          (id INT AUTO_INCREMENT PRIMARY KEY, 
                           task VARCHAR(255), 
                           priority VARCHAR(50), 
                           deadline DATE, 
                           completed BOOLEAN DEFAULT 0)''')
        conn.commit()
        cursor.close()
        conn.close()

def save_to_db(task, priority, deadline, completed):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (task, priority, deadline, completed) VALUES (%s, %s, %s, %s)", 
                       (task, priority, deadline, completed))
        conn.commit()
        cursor.close()
        conn.close()

def load_from_db():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()
        conn.close()
        task_list.delete(0, tk.END)
        for row in rows:
            completed_str = "(Completed)" if row[4] else ""
            task_details = f"{row[0]}: {row[1]} | {row[2]} | {row[3]} {completed_str}"
            task_list.insert(tk.END, task_details)

def delete_from_db(task_id):
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
        conn.commit()
        cursor.close()
        conn.close()

def toggle_theme():
    global dark_mode
    if dark_mode:
        app.config(bg="white")
        for widget in app.winfo_children():
            widget.config(bg="white", fg="black")
        dark_mode = False
    else:
        app.config(bg="black")
        for widget in app.winfo_children():
            widget.config(bg="black", fg="white")
        dark_mode = True

def add_task():
    task = task_entry.get().strip()
    priority = priority_var.get()
    deadline = deadline_entry.get().strip()
    
    if task:
        try:
            # Validate deadline format
            datetime.strptime(deadline, '%Y-%m-%d')
        except ValueError:
            messagebox.showwarning("Input Error", "Please enter a valid date in YYYY-MM-DD format.")
            return

        save_to_db(task, priority, deadline, 0)  # Save task to MySQL
        load_from_db()  # Refresh task list
        task_entry.delete(0, tk.END)
        deadline_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

def delete_task():
    try:
        selected_task = task_list.get(tk.ANCHOR)
        if selected_task:
            confirmation = messagebox.askyesno("Delete Task", "Are you sure you want to delete this task?")
            if confirmation:
                task_id = selected_task.split(":")[0]  # Extract ID
                delete_from_db(task_id)
                load_from_db()
    except IndexError:
        messagebox.showwarning("Delete Error", "No task selected!")

def edit_task():
    try:
        selected_task = task_list.get(tk.ANCHOR)
        task_id, task_info = selected_task.split(":", 1)
        task_details = task_info.strip().split(" | ")
        
        task_entry.delete(0, tk.END)
        task_entry.insert(0, task_details[0])
        priority_var.set(task_details[1])
        deadline_entry.delete(0, tk.END)
        deadline_entry.insert(0, task_details[2].split()[0])  # Remove "(Completed)" if present

        # Delete the task to allow editing and re-adding
        delete_from_db(task_id)
        load_from_db()
    except IndexError:
        messagebox.showwarning("Edit Error", "No task selected!")

def mark_task_complete():
    try:
        selected_task = task_list.get(tk.ANCHOR)
        task_id, task_info = selected_task.split(":", 1)
        task_details = task_info.strip().split(" | ")
        
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE tasks SET completed = 1 WHERE id = %s", (task_id,))
            conn.commit()
            cursor.close()
            conn.close()
            load_from_db()
    except IndexError:
        messagebox.showwarning("Mark Complete Error", "No task selected!")

def search_task():
    query = search_entry.get().lower()
    if not query:
        load_from_db()
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks WHERE LOWER(task) LIKE %s", (f"%{query}%",))
        rows = cursor.fetchall()
        conn.close()
        task_list.delete(0, tk.END)
        for row in rows:
            completed_str = "(Completed)" if row[4] else ""
            task_details = f"{row[0]}: {row[1]} | {row[2]} | {row[3]} {completed_str}"
            task_list.insert(tk.END, task_details)

# Drag-and-Drop Handlers
def on_drag_start(event):
    global dragging, dragging_index
    dragging = True
    dragging_index = task_list.nearest(event.y)

def on_drag_motion(event):
    if dragging:
        task_list.selection_clear(0, tk.END)
        task_list.selection_set(task_list.nearest(event.y))

def on_drag_release(event):
    global dragging, dragging_index
    if dragging:
        drop_index = task_list.nearest(event.y)
        if dragging_index != drop_index:
            # Implement drag-and-drop reordering logic if necessary
            pass  # For MySQL integration, ordering is managed via database
        dragging = False
        dragging_index = None

# GUI Setup
app = tk.Tk()
app.title("Advanced To-Do List with MySQL & Drag-and-Drop")
app.geometry("700x600")

# Task Entry
task_entry = tk.Entry(app, width=50)
task_entry.pack(pady=10)

# Deadline Entry
deadline_entry = tk.Entry(app, width=50)
deadline_entry.pack(pady=10)
deadline_entry.insert(0, "YYYY-MM-DD")

# Priority Dropdown
priority_var = tk.StringVar(app)
priority_var.set("Low")  # Default value
priority_menu = tk.OptionMenu(app, priority_var, "High", "Medium", "Low")
priority_menu.pack(pady=10)

# Task Listbox with Scrollbar
frame = tk.Frame(app)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_list = tk.Listbox(frame, width=80, height=15, yscrollcommand=scrollbar.set)
task_list.pack(side=tk.LEFT, fill=tk.BOTH)

scrollbar.config(command=task_list.yview)

task_list.bind("<Button-1>", on_drag_start)
task_list.bind("<B1-Motion>", on_drag_motion)
task_list.bind("<ButtonRelease-1>", on_drag_release)

# Add Task Button
add_button = tk.Button(app, text="Add Task", command=add_task)
add_button.pack(pady=10)

# Edit Task Button
edit_button = tk.Button(app, text="Edit Task", command=edit_task)
edit_button.pack(pady=5)

# Delete Task Button
delete_button = tk.Button(app, text="Delete Task", command=delete_task)
delete_button.pack(pady=5)

# Mark Complete Button
complete_button = tk.Button(app, text="Mark Task Complete", command=mark_task_complete)
complete_button.pack(pady=5)

# Search Feature
search_frame = tk.Frame(app)
search_frame.pack(pady=10)

search_entry = tk.Entry(search_frame, width=40)
search_entry.pack(side=tk.LEFT, padx=5)

search_button = tk.Button(search_frame, text="Search Task", command=search_task)
search_button.pack(side=tk.LEFT, padx=5)

# Toggle Theme
theme_button = tk.Button(app, text="Toggle Dark Mode", command=toggle_theme)
theme_button.pack

import tkinter as tk
from tkinter import ttk

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("500x600")
        
        # Data storage
        self.tasks = []
        
        # Create the UI layout
        self.create_widgets()
    
    def create_widgets(self):
        # ===== HEADER FRAME =====
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=50)
        header_frame.pack(side=tk.TOP, fill=tk.X)
        
        header_label = tk.Label(
            header_frame, 
            text="My To-Do List",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        header_label.pack(pady=10)
        
        # ===== INPUT FRAME =====
        input_frame = tk.Frame(self.root, bg="white")
        input_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        # Entry widget for new task
        self.entry_widget = tk.Entry(
            input_frame,
            font=("Arial", 12),
            width=35
        )
        self.entry_widget.pack(side=tk.LEFT, padx=5)
        
        # Add button
        add_button = tk.Button(
            input_frame,
            text="Add",
            font=("Arial", 11),
            width=8,
            command=self.add_task
        )
        add_button.pack(side=tk.LEFT, padx=5)
        
        # ===== LISTBOX FRAME =====
        listbox_frame = tk.Frame(self.root, bg="white")
        listbox_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Label for listbox
        listbox_label = tk.Label(
            listbox_frame,
            text="Tasks:",
            font=("Arial", 11, "bold"),
            bg="white"
        )
        listbox_label.pack(anchor=tk.W, pady=(0, 5))
        
        # Scrollbar for listbox
        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Listbox widget
        self.listbox_widget = tk.Listbox(
            listbox_frame,
            font=("Arial", 11),
            height=15,
            yscrollcommand=scrollbar.set
        )
        self.listbox_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox_widget.yview)
        
        # ===== BUTTON FRAME =====
        button_frame = tk.Frame(self.root, bg="white")
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)
        
        # Delete button
        delete_button = tk.Button(
            button_frame,
            text="Delete",
            font=("Arial", 11),
            width=12,
            bg="#e74c3c",
            fg="white",
            command=self.delete_task
        )
        delete_button.pack(side=tk.LEFT, padx=5)
        
        # Mark Complete button
        complete_button = tk.Button(
            button_frame,
            text="Mark Complete",
            font=("Arial", 11),
            width=12,
            bg="#27ae60",
            fg="white",
            command=self.mark_complete
        )
        complete_button.pack(side=tk.LEFT, padx=5)
        
        # Clear All button
        clear_button = tk.Button(
            button_frame,
            text="Clear All",
            font=("Arial", 11),
            width=12,
            bg="#95a5a6",
            fg="white",
            command=self.clear_all
        )
        clear_button.pack(side=tk.LEFT, padx=5)
    
    # ===== PLACEHOLDER FUNCTIONS =====
    def add_task(self):
        """Add a new task to the list"""
        pass
    
    def delete_task(self):
        """Delete selected task"""
        pass
    
    def mark_complete(self):
        """Mark selected task as complete"""
        pass
    
    def clear_all(self):
        """Clear all tasks"""
        pass
    
    def refresh_listbox(self):
        """Update the listbox display with current tasks"""
        pass

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()

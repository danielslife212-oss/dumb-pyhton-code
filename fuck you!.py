import tkinter as tk
from tkinter import messagebox
import time
import random

def create_window(number, screen_width, screen_height):
    window = tk.Toplevel()  # Create a new window
    window.title(f"Demo Window #{number}")
    window.geometry("200x100")
    
    # Random position: calculate x/y within screen bounds (subtract window size for visibility)
    x = random.randint(0, screen_width - 200)
    y = random.randint(0, screen_height - 100)
    window.geometry(f"200x100+{x}+{y}")  # Set position
    
    label = tk.Label(window, text=f"Fuck you! #{number}", font=("Arial", 12))
    label.pack(pady=10)
    
    close_button = tk.Button(window, text="Close", command=window.destroy)
    close_button.pack()

# Main function to create limited windows
def run_demo(max_windows=5):
    root = tk.Tk()  # Main hidden root window
    root.withdraw()  # Hide the root window
    
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    
    for i in range(1, max_windows + 1):
        create_window(i, screen_width, screen_height)
        time.sleep(0.1)  # Short delay for faster creation
    
    messagebox.showinfo("Demo Complete", "All windows created! They will close automatically in 5 seconds.")
    
    # Auto-close all after 60 seconds
    root.after(3000, root.quit)
    root.mainloop()

# Run the demo with 1000 windows
run_demo(1000)

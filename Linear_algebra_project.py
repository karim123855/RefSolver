import tkinter as tk
from tkinter import scrolledtext, messagebox

def swap_rows(lst, r1, r2):
    """Swap two rows in the matrix"""
    lst[r1], lst[r2] = lst[r2], lst[r1]

def Mult_w_num(lst, r, n):
    """Multiply a row by a scalar"""
    for j in range(len(lst[r])):
        lst[r][j] *= n

def Add_rows(lst, r1, r2, rsr):
    """Add two rows and store result in result row"""
    for k in range(len(lst[r1])):
        lst[rsr][k] = lst[r1][k] + lst[r2][k]

def mult_and_add(lst, r, rsr):
    """Eliminate element in rsr row using row r as pivot"""
    if lst[r][r] == 0:  # Avoid division by zero
        return
    factor = lst[rsr][r] / lst[r][r]
    for h in range(len(lst[r])):
        lst[rsr][h] = lst[rsr][h] - factor * lst[r][h]

def check_pivot(lst, col):
    """Ensure pivot element is 1 and not zero"""
    if lst[col][col] == 0:
        # Find a row below with non-zero element in current column
        for i in range(col + 1, len(lst)):
            if lst[i][col] != 0:
                swap_rows(lst, col, i)
                print(f"Swapped row {col} with row {i}")
                break
    
    # Make pivot element 1
    if lst[col][col] != 0 and lst[col][col] != 1:
        factor = 1 / lst[col][col]
        Mult_w_num(lst, col, factor)
        print(f"Multiplied row {col} by {factor:.2f}")

def gaussian_elimination(lst):
    """Perform Gaussian elimination to solve system of equations"""
    n = len(lst)
    
    # Forward elimination
    for i in range(n):
        print(f"\nStep {i+1}:")
        print_matrix(lst)
        
        # Ensure pivot is 1 and not zero
        check_pivot(lst, i)
        
        # Eliminate elements below the pivot
        for j in range(i + 1, n):
            mult_and_add(lst, i, j)
            print(f"Eliminated element in row {j} using row {i}")

def back_substitution(lst):
    """Perform back substitution to find solution"""
    n = len(lst)
    solution = [0] * n
    
    for i in range(n-1, -1, -1):
        solution[i] = lst[i][n]  # Last column is the constants
        for j in range(i+1, n):
            solution[i] -= lst[i][j] * solution[j]
        solution[i] /= lst[i][i]
    
    return solution

def print_matrix(lst):
    """Print the matrix in a readable format"""
    for row in lst:
        print("[", end="")
        for i, val in enumerate(row):
            if i == len(row) - 1:
                print(" |", end="")
            print(f" {val:6.2f}", end="")
        print(" ]")
    print()

def solve_system(lst):
    """Main function to solve the system of equations"""
    print("Original system:")
    print_matrix(lst)
    
    # Create a copy to avoid modifying original
    matrix = [row[:] for row in lst]
    
    # Perform Gaussian elimination
    gaussian_elimination(matrix)
    
    print("\nAfter Gaussian elimination:")
    print_matrix(matrix)
    
    # Perform back substitution
    solution = back_substitution(matrix)
    
    print("Solution:")
    for i, val in enumerate(solution):
        print(f"x{i+1} = {val:.2f}")
    
    return solution

# Tkinter GUI with input capability
def create_gui():
    # Create main window
    root = tk.Tk()
    root.title("Gaussian Elimination Solver")
    root.geometry("900x700")
    
    # Input frame
    input_frame = tk.Frame(root)
    input_frame.pack(padx=10, pady=10, fill=tk.X)
    
    # Equation size selection
    tk.Label(input_frame, text="Number of equations:", font=("Arial", 10)).grid(row=0, column=0, sticky="w")
    size_var = tk.StringVar(value="3")
    size_entry = tk.Entry(input_frame, textvariable=size_var, width=5, font=("Arial", 15))
    size_entry.grid(row=0, column=1, padx=5)
    
    # Matrix input frame
    matrix_frame = tk.Frame(root)
    matrix_frame.pack(padx=10, pady=5, fill=tk.X)
    
    # Output text widget
    output_text = scrolledtext.ScrolledText(root, width=100, height=25, font=("Courier", 12))
    output_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    
    # Redirect print statements to the text widget
    class TextRedirector:
        def __init__(self, text_widget):
            self.text_widget = text_widget
        
        def write(self, string):
            self.text_widget.insert(tk.END, string)
            self.text_widget.see(tk.END)
            self.text_widget.update_idletasks()
        
        def flush(self):
            pass
    
    # Store the original stdout
    original_stdout = __import__('sys').stdout
    
    # Global variables
    entries = []
    
    def create_matrix_input():
        nonlocal entries
        # Clear previous entries
        for widget in matrix_frame.winfo_children():
            widget.destroy()
        
        entries = []
        
        try:
            n = int(size_var.get())
            if n < 1 or n > 6:  # Limit to reasonable size
                messagebox.showerror("Error", "Please enter a number between 1 and 6")
                return
            
            # Create labels for variables
            for i in range(n):
                tk.Label(matrix_frame, text=f"Equation {i+1}:", font=("Arial", 12)).grid(row=i, column=0, sticky="w", padx=5, pady=2)
            
            # Create coefficient entries
            for i in range(n):
                row_entries = []
                for j in range(n + 1):  # +1 for the constant term
                    entry = tk.Entry(matrix_frame, width=8, font=("Arial", 12))
                    entry.grid(row=i, column=j + 1, padx=2, pady=2)
                    # Set default values for 3x3 case
                    if n == 3 and j < 3:
                        default_vals = [[1, -1, 1, 8], [2, 3, -1, -2], [3, -2, -9, 9]]
                        entry.insert(0, str(default_vals[i][j]))
                    elif n == 3 and j == 3:
                        default_vals = [[1, -1, 1, 8], [2, 3, -1, -2], [3, -2, -9, 9]]
                        entry.insert(0, str(default_vals[i][3]))
                    else:
                        if j < n:
                            entry.insert(0, "0")
                        else:
                            entry.insert(0, "0")
                    row_entries.append(entry)
                entries.append(row_entries)
            
            # Create variable labels
            for j in range(n):
                tk.Label(matrix_frame, text=f"x{j+1}", font=("Arial", 12, "bold")).grid(row=n, column=j + 1, pady=5)
            tk.Label(matrix_frame, text="=", font=("Arial", 12, "bold")).grid(row=n, column=n + 1, pady=5)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
    
    def get_matrix_from_entries():
        try:
            n = int(size_var.get())
            matrix = []
            for i in range(n):
                row = []
                for j in range(n + 1):
                    value = float(entries[i][j].get())
                    row.append(value)
                matrix.append(row)
            return matrix
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numbers in all fields")
            return None
    
    def run_calculation():
        matrix = get_matrix_from_entries()
        if matrix is not None:
            # Clear previous output
            output_text.delete(1.0, tk.END)
            # Redirect stdout to our text widget
            import sys
            sys.stdout = TextRedirector(output_text)
            # Run the solver
            try:
                solution = solve_system(matrix)
            except Exception as e:
                print(f"Error during calculation: {e}")
            # Restore stdout
            sys.stdout = original_stdout
    
    def clear_output():
        output_text.delete(1.0, tk.END)
    
    def clear_matrix():
        for i in range(len(entries)):
            for j in range(len(entries[i])):
                entries[i][j].delete(0, tk.END)
                entries[i][j].insert(0, "0")
    
    # Buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)
    
    tk.Button(button_frame, text="Create Matrix", command=create_matrix_input,
              bg="lightgreen", font=("Arial", 15)).pack(side=tk.LEFT, padx=5)
    
    tk.Button(button_frame, text="Run Solver", command=run_calculation,
              bg="lightblue", font=("Arial", 15)).pack(side=tk.LEFT, padx=5)
    
    tk.Button(button_frame, text="Clear Output", command=clear_output,
              bg="lightcoral", font=("Arial", 15)).pack(side=tk.LEFT, padx=5)
    
    tk.Button(button_frame, text="Clear Matrix", command=clear_matrix,
              bg="lightyellow", font=("Arial", 15)).pack(side=tk.LEFT, padx=5)
    
    # Create default 3x3 matrix on startup
    create_matrix_input()
    
    # Restore stdout when window closes
    def on_closing():
        import sys
        sys.stdout = original_stdout
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Run the GUI
    root.mainloop()

# Run the GUI
if __name__ == "__main__":
    create_gui()
import tkinter as tk
import math

def calculate():
    try:
        angle = float(entry_angle.get())
        unit = var_unit.get()
        func = var_func.get()

        if unit == "degrees":
            angle_rad = math.radians(angle)
        else:
            angle_rad = angle

        if func == "sin":
            result = math.sin(angle_rad)
        elif func == "cos":
            result = math.cos(angle_rad)
        elif func == "tan":
            result = math.tan(angle_rad)
        elif func == "asin":
            result = math.degrees(math.asin(angle)) if unit == "degrees" else math.asin(angle)
        elif func == "acos":
            result = math.degrees(math.acos(angle)) if unit == "degrees" else math.acos(angle)
        elif func == "atan":
            result = math.degrees(math.atan(angle)) if unit == "degrees" else math.atan(angle)

        label_result.config(text=f"Result: {result:.4f}")
    except ValueError:
        label_result.config(text="Error: Invalid input")
    except Exception as e:
        label_result.config(text=f"Error: {str(e)}")

root = tk.Tk()
root.title("Trigonometric Calculator")

tk.Label(root, text="Angle:").grid(row=0, column=0)
entry_angle = tk.Entry(root)
entry_angle.grid(row=0, column=1)

var_unit = tk.StringVar(value="degrees")
tk.Radiobutton(root, text="Degrees", variable=var_unit, value="degrees").grid(row=1, column=0)
tk.Radiobutton(root, text="Radians", variable=var_unit, value="radians").grid(row=1, column=1)

var_func = tk.StringVar(value="sin")
tk.Radiobutton(root, text="sin", variable=var_func, value="sin").grid(row=2, column=0)
tk.Radiobutton(root, text="cos", variable=var_func, value="cos").grid(row=2, column=1)
tk.Radiobutton(root, text="tan", variable=var_func, value="tan").grid(row=3, column=0)
tk.Radiobutton(root, text="asin", variable=var_func, value="asin").grid(row=3, column=1)
tk.Radiobutton(root, text="acos", variable=var_func, value="acos").grid(row=4, column=0)
tk.Radiobutton(root, text="atan", variable=var_func, value="atan").grid(row=4, column=1)

tk.Button(root, text="Calculate", command=calculate).grid(row=5, column=0, columnspan=2)

label_result = tk.Label(root, text="Result: ")
label_result.grid(row=6, column=0, columnspan=2)

root.mainloop()

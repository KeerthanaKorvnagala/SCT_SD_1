import tkinter as tk
from tkinter import ttk, messagebox

def convert_temperature():
    try:
        temp = float(entry_temp.get())
        unit = combo_unit.get()

        if unit == "Celsius (°C)":
            c = temp
            f = (temp * 9/5) + 32
            k = temp + 273.15
        elif unit == "Fahrenheit (°F)":
            c = (temp - 32) * 5/9
            f = temp
            k = c + 273.15
        elif unit == "Kelvin (K)":
            if temp < 0:
                messagebox.showwarning("Invalid Input", "Kelvin cannot be below 0 K (Absolute Zero).")
                return
            k = temp
            c = temp - 273.15
            f = (c * 9/5) + 32
        else:
            messagebox.showerror("Error", "Please select a valid unit.")
            return

        label_c_val.config(text=f"{c:.2f} °C")
        label_f_val.config(text=f"{f:.2f} °F")
        label_k_val.config(text=f"{k:.2f} K")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid numeric temperature.")

def clear_fields():
    entry_temp.delete(0, tk.END)
    label_c_val.config(text="-- °C")
    label_f_val.config(text="-- °F")
    label_k_val.config(text="-- K")

# Main Window Setup
root = tk.Tk()
root.title("Temperature Converter - Task 01")
root.geometry("380x320")
root.resizable(False, False)
root.configure(padx=20, pady=20)

# Title
title_label = tk.Label(root, text="Temperature Scale Converter", font=("Segoe UI", 14, "bold"))
title_label.pack(pady=(0, 15))

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(fill="x", pady=5)

tk.Label(input_frame, text="Enter Temperature:", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w", pady=5)
entry_temp = tk.Entry(input_frame, font=("Segoe UI", 10), width=18)
entry_temp.grid(row=0, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Select Input Scale:", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w", pady=5)
combo_unit = ttk.Combobox(input_frame, values=["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"], state="readonly", width=16)
combo_unit.current(0)
combo_unit.grid(row=1, column=1, padx=10, pady=5)

# Buttons Frame
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

btn_convert = tk.Button(btn_frame, text="Convert", command=convert_temperature, bg="#0078D7", fg="white", font=("Segoe UI", 10, "bold"), width=12)
btn_convert.grid(row=0, column=0, padx=5)

btn_clear = tk.Button(btn_frame, text="Clear", command=clear_fields, font=("Segoe UI", 10), width=10)
btn_clear.grid(row=0, column=1, padx=5)

# Results Frame
res_frame = tk.LabelFrame(root, text="Converted Values", font=("Segoe UI", 10, "bold"), padx=15, pady=10)
res_frame.pack(fill="x", pady=5)

tk.Label(res_frame, text="Celsius:", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
label_c_val = tk.Label(res_frame, text="-- °C", font=("Segoe UI", 10, "bold"))
label_c_val.grid(row=0, column=1, sticky="e", padx=20)

tk.Label(res_frame, text="Fahrenheit:", font=("Segoe UI", 10)).grid(row=1, column=0, sticky="w")
label_f_val = tk.Label(res_frame, text="-- °F", font=("Segoe UI", 10, "bold"))
label_f_val.grid(row=1, column=1, sticky="e", padx=20)

tk.Label(res_frame, text="Kelvin:", font=("Segoe UI", 10)).grid(row=2, column=0, sticky="w")
label_k_val = tk.Label(res_frame, text="-- K", font=("Segoe UI", 10, "bold"))
label_k_val.grid(row=2, column=1, sticky="e", padx=20)

root.mainloop()
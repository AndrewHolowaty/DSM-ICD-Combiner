# -*- coding: utf-8 -*-
"""
DSM/ICD Differential Diagnosis — Test Version (No API Required)
Compatible with Python 2 and 3.
"""

try:
    # For Python 3
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    # For Python 2
    import Tkinter as tk
    import tkMessageBox as messagebox

import random

def generate_differential(dsm_codes, icd_codes):
    """Generate a mock differential diagnosis for testing."""
    sample_conditions = [
        "Major Depressive Disorder",
        "Generalized Anxiety Disorder",
        "Post-Traumatic Stress Disorder",
        "Bipolar II Disorder",
        "Adjustment Disorder",
        "Obsessive-Compulsive Personality Traits",
        "Avoidant Personality Disorder",
        "Substance-Induced Mood Disorder"
    ]
    combined = dsm_codes + icd_codes
    random.shuffle(sample_conditions)
    diagnosis = sample_conditions[:3]
    return "Input Codes: {}\n\nPossible Differential:\n- {}".format(
        ", ".join(combined), "\n- ".join(diagnosis)
    )

def on_generate():
    dsm_input = dsm_entry.get()
    icd_input = icd_entry.get()

    dsm_codes = [x.strip() for x in dsm_input.split(",") if x.strip()]
    icd_codes = [x.strip() for x in icd_input.split(",") if x.strip()]

    if not dsm_codes and not icd_codes:
        messagebox.showwarning("Input Required", "Please enter at least one DSM or ICD code.")
        return

    result = generate_differential(dsm_codes, icd_codes)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)

# GUI setup
root = tk.Tk()
root.title("DSM/ICD Differential Diagnosis — Test Mode")
root.geometry("600x400")

tk.Label(root, text="Enter DSM Codes (comma separated):").pack(pady=5)
dsm_entry = tk.Entry(root, width=60)
dsm_entry.pack()

tk.Label(root, text="Enter ICD Codes (comma separated):").pack(pady=5)
icd_entry = tk.Entry(root, width=60)
icd_entry.pack()

tk.Button(root, text="Generate Differential", command=on_generate).pack(pady=10)

output_text = tk.Text(root, height=12, width=70)
output_text.pack(padx=10, pady=10)

root.mainloop()
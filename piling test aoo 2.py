from tkinter import messagebox, Tk

root = Tk()
root.withdraw()

steps = [
    "Is the site level and stable?",
    "Completed all pre-checks on hydraulics and stops?",
    "Wearing full PPE and high-vis?",
    "Have a spotter and clear of moving parts?",
    "Rig correctly positioned and pile ready?"
]

score = 0

for i, question in enumerate(steps, 1):
    if messagebox.askyesno(f"Step {i} of {len(steps)}", question):
        score += 1
        messagebox.showinfo("✅ Good", f"Step {i} passed!")
    else:
        messagebox.showwarning("❌ Stop", f"Fix Step {i} before continuing")
        break

if score == len(steps):
    messagebox.showinfo("✅ All Clear", f"Perfect! {score}/{len(steps)} - Safe to operate!")
else:
    messagebox.showwarning("Incomplete", f"You passed {score}/{len(steps)} steps. Fix the rest first!")

root.quit()

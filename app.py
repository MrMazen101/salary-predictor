"""Desktop window for the salary model: python app.py"""
import tkinter as tk

from model import build, load_salaries, predict, typical_error

BACKGROUND, PANEL, TEXT, MUTED, ACCENT, ERROR = "#0f172a", "#1e293b", "#f8fafc", "#94a3b8", "#38bdf8", "#f87171"


class SalaryApp:
    def __init__(self, root):
        self.model = build().fit(*load_salaries())
        root.title("Salary Predictor")
        root.configure(bg=BACKGROUND, padx=32, pady=28)
        root.resizable(False, False)

        tk.Label(root, text="Salary Predictor", bg=BACKGROUND, fg=TEXT, font=("Segoe UI", 22, "bold")).pack(anchor="w")
        tk.Label(root, text="Years of experience", bg=BACKGROUND, fg=MUTED, font=("Segoe UI", 12)).pack(anchor="w", pady=(18, 4))
        row = tk.Frame(root, bg=BACKGROUND)
        row.pack(fill="x")
        self.entry = tk.Entry(row, font=("Segoe UI", 16), bg=PANEL, fg=TEXT, insertbackground=TEXT, relief="flat", width=14)
        self.entry.pack(side="left", ipady=8, padx=(0, 10))
        tk.Button(row, text="Predict", command=self.show, font=("Segoe UI", 13, "bold"), bg=ACCENT, fg=BACKGROUND,
                  activebackground="#7dd3fc", relief="flat", padx=18, pady=6, cursor="hand2").pack(side="left")
        self.result = tk.Label(root, bg=BACKGROUND, fg=TEXT, font=("Segoe UI", 20, "bold"), anchor="w")
        self.result.pack(fill="x", pady=(22, 0))
        tk.Label(root, text=f"Average miss: about ${typical_error(1):,.0f}", bg=BACKGROUND, fg=MUTED,
                 font=("Segoe UI", 11)).pack(anchor="w", pady=(4, 0))
        root.bind("<Return>", lambda event: self.show())
        self.entry.focus()

    def show(self):
        try:
            self.result.config(text=f"${predict(self.model, self.entry.get()):,.0f} a year", fg=TEXT)
        except ValueError as problem:
            self.result.config(text=str(problem), fg=ERROR)


if __name__ == "__main__":
    window = tk.Tk()
    SalaryApp(window)
    window.mainloop()

# Файл формы: поля, кнопки, показ истории

import tkinter as tk
import getpass
import kazak_pr15_calc as calc


def readFields():
    """Прочитать поля: Партия, Палеты, Сутки."""
    return (
        party_entry.get().strip(),
        pallets_entry.get().strip(),
        days_entry.get().strip(),
    )


def render_history():
    """Показать историю. (Если строк нет — текст «История пуста»)"""
    history_text.config(state="normal")
    history_text.delete("1.0", tk.END)

    lines = calc.get_history()
    if lines:
        history_text.insert(tk.END, "\n".join(lines))
    else:
        history_text.insert(tk.END, "История пуста")

    history_text.config(state="disabled")


def on_calculate():
    """Кнопка «Рассчитать»: прочитать поля и вызвать файл расчёта."""
    party, pallets_raw, days_raw = readFields()
    employee = employee_entry.get().strip()

    phrase = calc.calculate(party, pallets_raw, days_raw, employee)
    result_var.set(phrase)
    render_history()


def on_clear():
    """Кнопка «Очистить»: очистить историю через файл расчёта."""
    calc.clear_history()
    render_history()


root = tk.Tk()
root.title("Хранение начислено")

tk.Label(root, text="Партия").grid(row=0, column=0, sticky="w", padx=8, pady=4)
party_entry = tk.Entry(root, width=20)
party_entry.grid(row=0, column=1, padx=8, pady=4)

tk.Label(root, text="Палеты").grid(row=1, column=0, sticky="w", padx=8, pady=4)
pallets_entry = tk.Entry(root, width=20)
pallets_entry.grid(row=1, column=1, padx=8, pady=4)

tk.Label(root, text="Сутки").grid(row=2, column=0, sticky="w", padx=8, pady=4)
days_entry = tk.Entry(root, width=20)
days_entry.grid(row=2, column=1, padx=8, pady=4)

tk.Label(root, text="Сотрудник").grid(row=3, column=0, sticky="w", padx=8, pady=4)
employee_entry = tk.Entry(root, width=20)
employee_entry.grid(row=3, column=1, padx=8, pady=4)

try:
    current_user = getpass.getuser()
except Exception:
    current_user = ""
if current_user:
    employee_entry.insert(0, current_user)

result_var = tk.StringVar(value="")

button_frame = tk.Frame(root)
button_frame.grid(row=4, column=0, columnspan=2, pady=8)

tk.Button(button_frame, text="Рассчитать", command=on_calculate).pack(side="left", padx=4)
tk.Button(button_frame, text="Очистить", command=on_clear).pack(side="left", padx=4)

tk.Label(root, textvariable=result_var).grid(
    row=5, column=0, columnspan=2, padx=8, pady=4
)

tk.Label(root, text="История").grid(row=6, column=0, sticky="w", padx=8, pady=(8, 0))

history_text = tk.Text(root, height=6, width=60, state="disabled")
history_text.grid(row=7, column=0, columnspan=2, padx=8, pady=4)

render_history()
root.mainloop()

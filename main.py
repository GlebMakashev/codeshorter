import tkinter as tk
from tkinter import messagebox
import python_minifier

def compress_code():
    source = input_text.get("1.0", tk.END).strip()
    if not source:
        messagebox.showwarning("Пусто", "Сначала вставьте код для укорачивания!")
        return

    try:
        minified = python_minifier.minify(
            source,
            rename_locals=True,
            rename_globals=True,
            remove_literal_statements=True,
            remove_annotations=True,
            hoist_literals=True
        )
        output_text.delete("1.0", tk.END)
        output_text.insert("1.0", minified)
        stats_label.config(text=f"Было: {len(source)} симв. -> Стало: {len(minified)} симв.")
    except Exception as e:
        messagebox.showerror("Ошибка в коде", f"Не удалось сжать код:\n{e}")

def copy_result():
    result = output_text.get("1.0", tk.END).strip()
    if result:
        root.clipboard_clear()
        root.clipboard_append(result)
        stats_label.config(text="Результат скопирован в буфер обмена!")

root = tk.Tk()
root.title("Укорачиватель Python-кода")
root.geometry("600x500")

tk.Label(root, text="1. Вставьте исходный код сюда:", font=("Arial", 10, "bold")).pack(pady=(10, 2))
input_text = tk.Text(root, height=10, font=("Consolas", 10))
input_text.pack(fill=tk.BOTH, expand=True, padx=15)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)
tk.Button(btn_frame, text="Укоротить код", command=compress_code, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), padx=15, pady=5).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Копировать результат", command=copy_result, padx=10, pady=5).pack(side=tk.LEFT, padx=5)

tk.Label(root, text="2. Готовый короткий код:", font=("Arial", 10, "bold")).pack(pady=(5, 2))
output_text = tk.Text(root, height=8, font=("Consolas", 10), bg="#f4f4f4")
output_text.pack(fill=tk.BOTH, expand=True, padx=15)

stats_label = tk.Label(root, text="Ожидание кода...", fg="gray")
stats_label.pack(pady=8)

root.mainloop()

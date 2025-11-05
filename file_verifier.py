import hashlib
import tkinter as tk
from tkinter import filedialog, messagebox

def choose_file():
    path = filedialog.askopenfilename()
    file_path_entry.delete(0, tk.END)
    file_path_entry.insert(0, path)

def verify_hash():
    file_path = file_path_entry.get()
    expected = expected_hash_entry.get().lower()
    algorithm = algo_var.get()

    try:
        hash_obj = hashlib.new(algorithm)
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_obj.update(chunk)

        calc = hash_obj.hexdigest()
        result_label.config(text=f"Calculated: {calc}")

        if calc == expected:
            messagebox.showinfo("Result", "✅ Hash Matched — File is Authentic")
        else:
            messagebox.showerror("Result", "❌ Hash Mismatch — File May Be Altered")

    except Exception as e:
        messagebox.showerror("Error", str(e))

app = tk.Tk()
app.title("File Hash Verifier")

tk.Label(app, text="File Path:").grid(row=0, column=0)
file_path_entry = tk.Entry(app, width=50)
file_path_entry.grid(row=0, column=1)
tk.Button(app, text="Browse", command=choose_file).grid(row=0, column=2)

tk.Label(app, text="Expected Hash:").grid(row=1, column=0)
expected_hash_entry = tk.Entry(app, width=50)
expected_hash_entry.grid(row=1, column=1)

tk.Label(app,text="Choose Algorithm").grid(row=2,column=1)
tk.Label(app, text="Algorithm:").grid(row=3, column=0)
algo_var = tk.StringVar(value="sha256")
tk.OptionMenu(app, algo_var, "sha256", "sha1", "sha512", "md5").grid(row=3, column=1)

tk.Button(app, text="Verify", command=verify_hash).grid(row=4, column=1)

result_label = tk.Label(app, text="")
result_label.grid(row=5, column=1)

app.mainloop()

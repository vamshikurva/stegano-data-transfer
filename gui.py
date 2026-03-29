import tkinter as tk
from tkinter import filedialog, messagebox

from utils.keygen import generate_key
from crypto.encrypt import encrypt, decrypt
from crypto.hash import generate_hash, verify_hash
from utils.compression import compress, decompress
from stego.encode import encode
from stego.decode import decode


# ----------- FUNCTIONS ----------- #

def select_input():
    path = filedialog.askopenfilename(filetypes=[("PNG files", "*.png")])
    input_path.set(path)


def select_output():
    path = filedialog.asksaveasfilename(defaultextension=".png")
    output_path.set(path)


def encode_btn():
    try:
        message = msg_box.get("1.0", tk.END).strip().encode()
        password = password_entry.get()

        if not message or not password:
            messagebox.showerror("Error", "Message & password required")
            return

        key = generate_key(password)

        compressed = compress(message)
        hash_val = generate_hash(compressed).encode()
        final_data = compressed + b'||' + hash_val

        encrypted = encrypt(final_data, key)

        encode(input_path.get(), output_path.get(), encrypted)

        messagebox.showinfo("Success", "Data encoded successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def decode_btn():
    try:
        password = password_entry.get()

        if not password:
            messagebox.showerror("Error", "Password required")
            return

        key = generate_key(password)

        extracted = decode(input_path.get())

        if extracted is None:
            messagebox.showerror("Error", "No hidden data found")
            return

        decrypted = decrypt(extracted, key)

        compressed, hash_val = decrypted.split(b'||')

        if verify_hash(compressed, hash_val.decode()):
            original = decompress(compressed)

            msg_box.delete("1.0", tk.END)
            msg_box.insert(tk.END, original.decode())

            messagebox.showinfo("Success", "Message decoded!")

        else:
            messagebox.showerror("Error", "Integrity check failed")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ----------- UI ----------- #

root = tk.Tk()
root.title("Steganography Tool")
root.geometry("450x500")

input_path = tk.StringVar()
output_path = tk.StringVar()

tk.Label(root, text="Input Image").pack()
tk.Entry(root, textvariable=input_path, width=50).pack()
tk.Button(root, text="Browse", command=select_input).pack(pady=5)

tk.Label(root, text="Output Image").pack()
tk.Entry(root, textvariable=output_path, width=50).pack()
tk.Button(root, text="Save As", command=select_output).pack(pady=5)

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)

tk.Label(root, text="Message").pack()
msg_box = tk.Text(root, height=10, width=50)
msg_box.pack(pady=5)

tk.Button(root, text="Encode", width=15, command=encode_btn).pack(pady=10)
tk.Button(root, text="Decode", width=15, command=decode_btn).pack()

root.mainloop()
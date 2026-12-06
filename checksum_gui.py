# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

# متغیرهای اصلی برنامه
total = 0
count_zeros = 0
count_ones = 0

def add_number():
    global total, count_zeros, count_ones
    
    # گرفتن متن از کادر ورودی
    user_input = entry.get()
    
    try:
        number = int(user_input)
        
        if number == 0:
            total += 0
            count_zeros += 1
            update_status(f"صفر ثبت شد. جمع فعلی: {total}")
        elif number == 1:
            total += 1
            count_ones += 1
            update_status(f"یک ثبت شد. جمع فعلی: {total}")
        else:
            messagebox.showwarning("خطا", "لطفاً فقط عدد 0 یا 1 وارد کنید.")
            
    except ValueError:
        messagebox.showerror("خطا", "ورودی نامعتبر است. لطفاً یک عدد وارد کنید.")
        
    # پاک کردن کادر ورودی برای عدد بعدی
    entry.delete(0, tk.END)

def finish():
    # بررسی زوج یا فرد بودن
    if total % 2 == 0:
        parity = "زوج"
    else:
        parity = "فرد"
        
    result_text = (
        f"--- نتیجه نهایی ---\n"
        f"تعداد صفرها: {count_zeros}\n"
        f"تعداد یک‌ها: {count_ones}\n"
        f"جمع کل: {total}\n"
        f"جمع نهایی یک عدد {parity} است."
    )
    # نمایش نتیجه در یک پنجره پیام
    messagebox.showinfo("نتیجه", result_text)

def update_status(text):
    # آپدیت کردن متنی که در پایین پنجره نمایش داده می‌شود
    status_label.config(text=text)

# ساخت پنجره اصلی
root = tk.Tk()
root.title("برنامه چک سام")
root.geometry("350x250")
root.config(bg="#f0f0f0")

# عنوان برنامه
title_label = tk.Label(root, text="برنامه چک سام (جمع اعداد 0 و 1)", font=("Tahoma", 12, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

# کادر ورودی
entry = tk.Entry(root, font=("Tahoma", 14), justify="center")
entry.pack(pady=10)

# دکمه افزودن عدد
add_btn = tk.Button(root, text="افزودن عدد", font=("Tahoma", 11), bg="#4CAF50", fg="white", command=add_number)
add_btn.pack(pady=5)

# دکمه پایان و مشاهده نتیجه
finish_btn = tk.Button(root, text="پایان و مشاهده نتیجه", font=("Tahoma", 11), bg="#2196F3", fg="white", command=finish)
finish_btn.pack(pady=5)

# متنی برای نمایش وضعیت (جمع فعلی)
status_label = tk.Label(root, text="منتظر ورودی...", font=("Tahoma", 10), bg="#f0f0f0", fg="#333")
status_label.pack(pady=10)

# اجرای برنامه
root.mainloop()

import tkinter as tk 
import speech_recognition as sr 
import os
import wikipedia
from tkinter import messagebox

win = tk.Tk()
win.geometry("400x500")
win.title("دستیار صوتی")

r = sr.Recognizer()

def speach_button():
    messagebox.showinfo(title="اطلاع", message=" کلیک کنید. بعد از نمایش پیام گوش میدهم دستور خود را واضح بیان کنیدspeachسلام! برای استفاده از دستیار صوتی روی دکمه")
    while True:
        try:
            messagebox.showinfo(title="گوش میدهم", message="گوش میدهم")
            with sr.Microphone() as source:
                audio = r.listen(source)

                text = r.recognize_google(audio, language="fa-ir")

                if 'مرورگر' in text or "browser" in text:
                    os.system('start chrome')

                elif 'تنظیمات' in text or "setting" in text:
                    os.system('start ms-settings:')

                elif 'خروج' in text or 'exit' in text:
                    messagebox.showinfo(title="دستیار صوتی", message="خدانگهدار")
                    break;

                elif 'فایل' in text:
                    os.system("start Explorer")

                elif "آهنگ" in text or "music" in text:
                    os.startfile("C:/Users/Arya/Music")

                elif "یادداشت" in text:
                    os.system("start Notepad")

                elif "ادیتور" in text or "open editor "in text:
                    os.startfile("C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Visual Studio Code\\Visual Studio Code.lnk")

                elif "ارائه" in text:
                    root = tk.Tk()
                    root.geometry("400x500")
                    root.title("")

                    def search_button():
                        wikipedia.set_lang("fa")

                        b = wikipedia.summary(entry.get())
                        messagebox.showinfo(title="تحقیق", message=b)

                    entry = tk.Entry(master=root)
                    entry.pack()

                    but = tk.Button(root, text="سرچ", command=search_button)
                    but.pack()

                    root.mainloop()

                else:
                    messagebox.showerror(title="خطا", message="متوجه نشدم")


        except ConnectionError:
            messagebox.showerror(title="خطا", message="اینترنت خود را بررسی کنید")
        
        except sr.UnknownValueError:
            messagebox.showerror(title="خطا", message="صدا را نیافتم")
        


lb = tk.Label(text="Arya Ghamari", font=30)
lb.pack()

but = tk.Button(win, text="speach", command=speach_button, width=20, height=13)
but.pack()

win.mainloop()
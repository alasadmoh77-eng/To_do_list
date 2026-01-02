import customtkinter as ctk
import os

# الإعدادات العامة للمظهر
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TodoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("برنامج إدارة المهام - To-Do List")
        self.geometry("500x600")
        
        # ملف تخزين المهام
        self.filename = "tasks.txt"
        
        # إعداد واجهة المستخدم
        self.setup_ui()
        
        # تحميل المهام من الملف
        self.load_tasks()

    def setup_ui(self):
        # العنوان الرئيسي
        self.label_title = ctk.CTkLabel(self, text="قائمة المهام اليومية", font=ctk.CTkFont(family="Arial", size=24, weight="bold"))
        self.label_title.pack(pady=20)

        # إطار الإدخال
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.pack(padx=20, pady=10, fill="x")

        self.task_entry = ctk.CTkEntry(self.input_frame, placeholder_text="أضف مهمة جديدة هنا...", font=("Arial", 14), height=40)
        self.task_entry.pack(side="left", padx=10, pady=10, expand=True, fill="x")
        self.task_entry.bind("<Return>", lambda event: self.add_task())

        self.add_button = ctk.CTkButton(self.input_frame, text="إضافة", command=self.add_task, font=("Arial", 14), width=100, height=40)
        self.add_button.pack(side="right", padx=10, pady=10)

        # إطار عرض المهام (قابل للتمرير)
        self.scrollable_frame = ctk.CTkScrollableFrame(self, label_text="مهامي")
        self.scrollable_frame.pack(padx=20, pady=20, expand=True, fill="both")
        
        self.tasks = []

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            self.create_task_row(task_text)
            self.task_entry.delete(0, 'end')
            self.save_tasks()

    def create_task_row(self, text):
        # إنشاء صف للمهمة
        task_frame = ctk.CTkFrame(self.scrollable_frame)
        task_frame.pack(fill="x", pady=5)

        label = ctk.CTkLabel(task_frame, text=text, font=("Arial", 14), anchor="w")
        label.pack(side="left", padx=10, pady=5, expand=True, fill="x")

        delete_btn = ctk.CTkButton(task_frame, text="حذف", fg_color="#e74c3c", hover_color="#c0392b", 
                                   width=60, height=30, command=lambda: self.delete_task(task_frame, text))
        delete_btn.pack(side="right", padx=10, pady=5)
        
        # إضافة المهمة للقائمة (لغرض الحفظ)
        self.tasks.append(text)

    def delete_task(self, frame, text):
        frame.destroy()
        if text in self.tasks:
            self.tasks.remove(text)
        self.save_tasks()

    def save_tasks(self):
        # حفظ المهام في ملف نصي
        with open(self.filename, "w", encoding="utf-8") as f:
            for task in self.tasks:
                f.write(task + "\n")

    def load_tasks(self):
        # تحميل المهام من الملف عند التشغيل
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                lines = f.readlines()
                for line in lines:
                    task = line.strip()
                    if task:
                        self.create_task_row(task)

if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()

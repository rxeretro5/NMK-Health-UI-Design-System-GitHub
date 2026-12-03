"""CustomTkinter main window using the NMK widget theme."""
import argparse
from pathlib import Path

import customtkinter as ctk

def create_demo():
    ctk.set_default_color_theme(str(Path(__file__).with_name("nmk-theme.json")))
    ctk.set_appearance_mode("light")
    root = ctk.CTk()
    root.title("NMK Health UI · CustomTkinter")
    root.geometry("690x430")
    root.minsize(410, 345)
    panel = ctk.CTkFrame(root)
    panel.pack(fill="both", expand=True, padx=22, pady=22)
    dark = ctk.StringVar(value="off")
    switch = ctk.CTkSwitch(panel, text="โหมดมืด", variable=dark, onvalue="on", offvalue="off",
                          command=lambda: ctk.set_appearance_mode("dark" if dark.get()=="on" else "light"))
    switch.pack(anchor="e", padx=18, pady=12)
    title = ctk.CTkLabel(panel,text="ตั้งค่าข้อมูลตัวอย่าง",font=ctk.CTkFont(family="Tahoma",size=26,weight="bold"))
    title.pack(anchor="w",padx=20)
    name = ctk.CTkEntry(panel,placeholder_text="ชื่อโปรแกรม",font=ctk.CTkFont(family="Tahoma",size=14))
    name.pack(fill="x",padx=20,pady=14)
    status = ctk.CTkLabel(panel,text="พร้อมใช้งาน · ข้อมูลจำลอง")
    status.pack(anchor="w",padx=20)
    progress = ctk.CTkProgressBar(panel)
    progress.set(0)
    progress.pack(fill="x",padx=20,pady=12)
    def save():
        label = name.get().strip()
        progress.set(1 if label else 0)
        status.configure(text=f"บันทึกชื่อ {label} ในตัวอย่างแล้ว" if label else "กรุณากรอกชื่อโปรแกรม")
    button = ctk.CTkButton(panel,text="บันทึกค่าทดลอง",command=save)
    button.pack(anchor="w",padx=20,pady=8)
    return root, switch, name, button, status

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--smoke-test",action="store_true")
    args=parser.parse_args()
    app, switch, name, button, status = create_demo()
    if args.smoke_test:
        app.update()
        switch.toggle()
        name.insert(0,"NMK Test")
        button.invoke()
        assert "NMK Test" in status.cget("text")
        app.destroy()
    else:
        app.mainloop()


"""A standard-library Tk/ttk demo and reusable style registration."""
import argparse
from pathlib import Path
import sys
import tkinter as tk
from tkinter import ttk

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from design_tokens.colors import colors

def apply_theme(root, mode="light"):
    c = colors(mode)
    style = ttk.Style(root)
    style.theme_use("clam")
    root.configure(background=c["background"])
    style.configure("TFrame", background=c["background"])
    style.configure("Card.TFrame", background=c["surface"])
    style.configure("TLabel", background=c["background"], foreground=c["textPrimary"], font=("Tahoma", 11))
    style.configure("Title.TLabel", foreground=c["primary"], font=("Tahoma", 23, "bold"))
    style.configure("TButton", background=c["surface"], foreground=c["textPrimary"], bordercolor=c["borderStrong"],
                    padding=(12, 7), font=("Tahoma", 10))
    style.configure("Primary.TButton", background=c["primary"], foreground=c["onPrimary"], bordercolor=c["primary"])
    style.map("TButton", background=[("disabled", c["disabled"]), ("active",c["selection"])],
              foreground=[("disabled",c["textMuted"]),("active",c["textPrimary"])],
              bordercolor=[("focus",c["focus"])])
    style.map("Primary.TButton", background=[("disabled",c["disabled"]),("pressed",c["active"]),("active",c["hover"])],
              foreground=[("disabled",c["textMuted"]),("!disabled",c["onPrimary"])])
    style.configure("Treeview", fieldbackground=c["surface"], background=c["surface"],
                    foreground=c["textPrimary"], rowheight=29, font=("Tahoma",10), bordercolor=c["border"])
    style.configure("Treeview.Heading", background=c["surfaceTint"], foreground=c["textPrimary"], font=("Tahoma",10,"bold"))
    style.map("Treeview", background=[("selected",c["selection"])], foreground=[("selected",c["textPrimary"])])
    style.configure("TNotebook", background=c["background"], bordercolor=c["border"])
    style.configure("TNotebook.Tab", background=c["surface"], foreground=c["textPrimary"], padding=(12,7))
    style.map("TNotebook.Tab", background=[("selected",c["selection"]),("active",c["surfaceTint"])])
    style.configure("Horizontal.TProgressbar", background=c["primary"], troughcolor=c["surfaceTint"], bordercolor=c["border"])
    style.configure("TEntry", fieldbackground=c["surface"], foreground=c["textPrimary"], padding=5)
    style.map("TEntry", bordercolor=[("focus",c["focus"])])
    return c

def create_demo(root):
    root.title("NMK Health UI · Tkinter")
    root.geometry("760x490")
    root.minsize(420, 350)
    mode = tk.StringVar(value="light")
    main = ttk.Frame(root, padding=18)
    main.pack(fill="both", expand=True)
    headline = ttk.Frame(main)
    headline.pack(fill="x")
    ttk.Label(headline, text="ทะเบียนข้อมูลตัวอย่าง", style="Title.TLabel", wraplength=360).pack(side="left")
    def toggle():
        mode.set("dark" if mode.get() == "light" else "light")
        apply_theme(root, mode.get())
        toggle_button.configure(text="โหมดสว่าง" if mode.get() == "dark" else "โหมดมืด")
    toggle_button = ttk.Button(headline,text="โหมดมืด",command=toggle)
    toggle_button.pack(side="right")
    tabs=ttk.Notebook(main)
    tabs.pack(fill="both",expand=True,pady=12)
    first=ttk.Frame(tabs,padding=12)
    second=ttk.Frame(tabs,padding=12)
    tabs.add(first,text="รายการ")
    tabs.add(second,text="ประมวลผล")
    ttk.Label(first,text="ค้นหาชื่อรายการ").pack(anchor="w")
    query=tk.StringVar()
    ttk.Entry(first,textvariable=query).pack(fill="x",pady=5)
    table=ttk.Treeview(first,columns=("name","count"),show="headings")
    table.heading("name",text="รายการ")
    table.heading("count",text="จำนวน")
    table.column("name",width=220)
    table.column("count",width=100)
    table.pack(fill="both",expand=True)
    rows=[("ข้อมูลพื้นที่",32),("สรุปบริการ",74),("ตรวจสอบรายการ",18)]
    def load(*_):
        for row in table.get_children():
            table.delete(row)
        for name,count in rows:
            if query.get().casefold() in name.casefold():
                table.insert("","end",values=(name,count))
    query.trace_add("write",load)
    load()
    progress=ttk.Progressbar(second,mode="determinate",maximum=100)
    progress.pack(fill="x",pady=12)
    status=tk.StringVar(value="พร้อมเริ่ม")
    ttk.Label(second,textvariable=status).pack(anchor="w")
    def step(value):
        progress.configure(value=value)
        if value == 100:
            status.set("ประมวลผลสำเร็จ")
            start.state(["!disabled"])
            return
        root.after(70,step,value+10)
    def run():
        start.state(["disabled"])
        status.set("กำลังประมวลผล")
        step(0)
    start=ttk.Button(second,text="เริ่มทดลอง",style="Primary.TButton",command=run)
    start.pack(pady=12,anchor="w")
    apply_theme(root)
    return toggle, query, table

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--smoke-test",action="store_true")
    args=parser.parse_args()
    app=tk.Tk()
    toggle, query, table = create_demo(app)
    if args.smoke_test:
        app.update()
        assert len(table.get_children()) == 3
        query.set("พื้นที่")
        toggle()
        app.update()
        assert len(table.get_children()) == 1
        app.destroy()
        print("Tkinter smoke test passed")
    else:
        app.mainloop()


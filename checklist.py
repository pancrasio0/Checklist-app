import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
import platform

BG_MAIN = "#0d0d0d"
BG_CARD = "#1a1a1a"
BG_CARD_COMPLETE = "#0f2b0f"
BG_INPUT = "#2d2d2d"
FG_TEXT = "#e0e0e0"
FG_SUBTEXT = "#a0a0a0"
ACCENT_CYAN = "#00f3ff"
ACCENT_GREEN = "#00ff41"
ACCENT_RED = "#ff0055"
BORDER_COLOR = "#333333"  

FONT_MAIN = ("Consolas", 10)
FONT_BOLD = ("Consolas", 10, "bold")
FONT_HEADER = ("Segoe UI", 12, "bold")
FONT_TITLE = ("Segoe UI", 14, "bold")

DATA_FILE = "checklist_data.json"

class ChecklistApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CHECKLIST")
        self.root.geometry("1100x700")
        
        self.root.configure(bg=BG_MAIN)
        self.root.option_add("*Background", BG_MAIN)
        self.root.option_add("*Foreground", FG_TEXT)
        self.root.option_add("*Entry*Background", BG_INPUT)
        self.root.option_add("*Entry*Foreground", FG_TEXT)
        self.root.option_add("*Entry*Relief", "flat")
        self.root.option_add("*Entry*InsertBackground", "white")
        
        self.items = []
        self.categories = set()
        
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        control_frame = tk.Frame(self.root, pady=15, bg=BG_MAIN)
        control_frame.pack(fill="x")
        
        btn_add = tk.Button(control_frame, text="[ NUEVA CATEGORÍA ]", command=self.add_new_category_dialog, 
                            bg=BG_CARD, fg=ACCENT_CYAN, font=FONT_BOLD, 
                            activebackground=ACCENT_CYAN, activeforeground="black",
                            relief="flat", borderwidth=0, padx=15, pady=5)
        btn_add.pack(pady=5)
        
        self.canvas = tk.Canvas(self.root, bg=BG_MAIN, highlightthickness=0)
        
        self.scrollbar_y = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        
        self.scrollable_frame = tk.Frame(self.canvas, bg=BG_MAIN)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas_frame = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        self.canvas.bind("<Configure>", self.on_canvas_configure)

        self.canvas.configure(yscrollcommand=self.scrollbar_y.set)

        self.scrollbar_y.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.root.bind_all("<MouseWheel>", self._on_mousewheel)

        self.category_widgets = {}

    def on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_frame, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def add_new_category_dialog(self):
        cat_name = simpledialog.askstring("INPUT REQ", "NOMBRE CATEGORÍA:")
        if cat_name and cat_name not in self.categories:
            self.create_category_ui(cat_name)
            self.categories.add(cat_name)
            self.save_data()
        elif cat_name in self.categories:
            messagebox.showwarning("ERROR", "DUPLICADO.")

    def create_category_ui(self, cat_name):
        if cat_name in self.category_widgets: return

        idx = len(self.category_widgets)
        row = idx // 3
        col = idx % 3
        cat_frame = tk.Frame(self.scrollable_frame, bg=BG_CARD, padx=2, pady=2)
        cat_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")

        self.scrollable_frame.grid_columnconfigure(0, weight=1)
        self.scrollable_frame.grid_columnconfigure(1, weight=1)
        self.scrollable_frame.grid_columnconfigure(2, weight=1)

        inner_frame = tk.Frame(cat_frame, bg=BG_CARD, padx=10, pady=10)
        inner_frame.pack(fill="both", expand=True)

        header_frame = tk.Frame(inner_frame, bg=BG_CARD)
        header_frame.pack(fill="x", pady=(0, 10))
        
        header_lbl = tk.Label(header_frame, text=cat_name.upper(), font=FONT_HEADER, 
                              bg=BG_CARD, fg=ACCENT_CYAN, anchor="w")
        header_lbl.pack(side="left", fill="x", expand=True)

        del_btn = tk.Button(header_frame, text="X", command=lambda: self.delete_category(cat_name), 
                            bg=BG_CARD, fg=ACCENT_RED, font=FONT_BOLD,
                            activebackground=ACCENT_RED, activeforeground="white",
                            relief="flat", bd=0)
        del_btn.pack(side="right")

        cols_frame = tk.Frame(inner_frame, bg=BG_CARD)
        cols_frame.pack(fill="x", pady=(0, 5))
        tk.Label(cols_frame, text="ÍTEM", width=18, anchor="w", font=("Consolas", 8), bg=BG_CARD, fg=FG_SUBTEXT).pack(side="left")
        tk.Label(cols_frame, text="ACT", width=5, font=("Consolas", 8), bg=BG_CARD, fg=FG_SUBTEXT).pack(side="left")
        tk.Label(cols_frame, text="REQ", width=5, font=("Consolas", 8), bg=BG_CARD, fg=FG_SUBTEXT).pack(side="left")

        items_frame = tk.Frame(inner_frame, bg=BG_CARD)
        items_frame.pack(fill="both", expand=True, pady=5)

        add_btn = tk.Button(inner_frame, text="+ AGREGAR ÍTEM", command=lambda: self.add_item_ui(cat_name), 
                            bg=BG_INPUT, fg=FG_TEXT, font=("Consolas", 9),
                            activebackground=BG_INPUT, activeforeground=ACCENT_CYAN,
                            relief="flat")
        add_btn.pack(fill="x", pady=5)

        self.category_widgets[cat_name] = {
            "frame": cat_frame,
            "inner_frame": inner_frame,
            "header": header_lbl,
            "header_frame": header_frame,
            "cols_frame": cols_frame,
            "items_frame": items_frame,
            "del_btn": del_btn
        }

    def delete_category(self, cat_name):
        if messagebox.askyesno("CONFIRMAR ELIMINACION", f"ELIMINAR CATEGORIA '{cat_name}'?"):
            self.items = [i for i in self.items if i["category"] != cat_name]
            self.categories.remove(cat_name)
            self.category_widgets.pop(cat_name)["frame"].destroy()
            self.rebuild_grid()
            self.save_data()

    def rebuild_grid(self):
        for cat, w in self.category_widgets.items():
            w["frame"].destroy()
        self.category_widgets.clear()
        
        current_cats = sorted(list(self.categories))
        self.categories.clear()
        for cat in current_cats:
            self.categories.add(cat)
            self.create_category_ui(cat)
            cat_items = [i for i in self.items if i["category"] == cat]
            for item in cat_items:
                self.render_item_row(cat, item)
            self.update_category_status(cat)

    def add_item_ui(self, cat_name, name="", current=0, expected=1):
        new_item = {"name": name, "current": current, "expected": expected, "category": cat_name}
        self.items.append(new_item)
        self.render_item_row(cat_name, new_item)
        self.update_category_status(cat_name)
        self.save_data()

    def render_item_row(self, cat_name, item_dict):
        if cat_name not in self.category_widgets: return
        parent = self.category_widgets[cat_name]["items_frame"]
        
        row_frame = tk.Frame(parent, bg=BG_CARD, pady=2, highlightthickness=0)
        row_frame.pack(fill="x", pady=1)

        name_var = tk.StringVar(value=item_dict["name"])
        curr_var = tk.IntVar(value=item_dict["current"])
        exp_var = tk.IntVar(value=item_dict["expected"])

        name_var.trace_add("write", lambda *a: self.on_item_change(item_dict, "name", name_var, cat_name))
        curr_var.trace_add("write", lambda *a: self.on_item_change(item_dict, "current", curr_var, cat_name))
        exp_var.trace_add("write", lambda *a: self.on_item_change(item_dict, "expected", exp_var, cat_name))

        tk.Entry(row_frame, textvariable=name_var, width=18, font=FONT_MAIN, bg=BG_INPUT, fg=FG_TEXT, insertbackground="white").pack(side="left", padx=(2,2))
        
        curr_entry = tk.Entry(row_frame, textvariable=curr_var, width=5, justify="center", font=FONT_MAIN, bg=BG_INPUT, fg=FG_TEXT, insertbackground="white")
        curr_entry.pack(side="left", padx=2)
        
        tk.Entry(row_frame, textvariable=exp_var, width=5, justify="center", font=FONT_MAIN, bg=BG_INPUT, fg=FG_TEXT, insertbackground="white").pack(side="left", padx=2)

        tk.Button(row_frame, text="x", command=lambda: self.delete_item(item_dict, row_frame, cat_name), 
                  bg=BG_CARD, fg=ACCENT_RED, activebackground=BG_CARD, activeforeground="white",
                  bd=0, relief="flat", font=FONT_BOLD, width=2).pack(side="left", padx=2)

        item_dict["_curr_entry_widget"] = curr_entry
        item_dict["_row_frame"] = row_frame
        self.update_row_color(item_dict)

    def on_item_change(self, item_dict, field, var, cat_name):
        try:
            item_dict[field] = var.get()
        except:
            if field in ["current", "expected"]: item_dict[field] = 0
        self.update_row_color(item_dict)
        self.update_category_status(cat_name)
        self.save_data()

    def update_row_color(self, item_dict):
        w = item_dict.get("_curr_entry_widget")
        row_f = item_dict.get("_row_frame")
        
        if not w: return
        try:
            c, e = int(item_dict["current"]), int(item_dict["expected"])
            if c >= e:
                w.config(bg=BG_INPUT, fg=ACCENT_GREEN)
                if row_f: row_f.config(highlightbackground=ACCENT_GREEN, highlightthickness=1)
            else:
                w.config(bg=BG_INPUT, fg=FG_TEXT)
                if row_f: row_f.config(highlightbackground=BG_CARD, highlightthickness=0)
        except:
            w.config(bg=BG_INPUT, fg=FG_TEXT)
            if row_f: row_f.config(highlightbackground=BG_CARD, highlightthickness=0)

    def update_category_status(self, cat_name):
        if cat_name not in self.category_widgets: return
        items = [i for i in self.items if i["category"] == cat_name]
        
        all_ok = True if items else False
        for i in items:
            try:
                if int(i["current"]) < int(i["expected"]):
                    all_ok = False; break
            except: all_ok = False; break
        
        widgets = self.category_widgets[cat_name]
        header = widgets["header"]
        
        bg_target = BG_CARD_COMPLETE if all_ok else BG_CARD
        
        widgets["inner_frame"].config(bg=bg_target)
        widgets["header_frame"].config(bg=bg_target)
        widgets["cols_frame"].config(bg=bg_target)
        widgets["items_frame"].config(bg=bg_target)
        widgets["header"].config(bg=bg_target)
        widgets["del_btn"].config(bg=bg_target, activebackground=bg_target)
        
        for child in widgets["cols_frame"].winfo_children():
            child.config(bg=bg_target)

        if all_ok:
            header.config(fg=ACCENT_GREEN)
        else:
            header.config(fg=ACCENT_CYAN)

    def delete_item(self, item_dict, row_frame, cat_name):
        row_frame.destroy()
        if item_dict in self.items: self.items.remove(item_dict)
        self.update_category_status(cat_name)
        self.save_data()

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            self.create_category_ui("SYSTEM")
            self.categories.add("SYSTEM")
            return
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            for item in data:
                cat = item.get("category", "SYSTEM")
                item["category"] = cat
                if cat not in self.category_widgets:
                    self.create_category_ui(cat)
                    self.categories.add(cat)
                self.items.append(item)
                self.render_item_row(cat, item)
            for cat in self.categories: self.update_category_status(cat)
        except:
             self.create_category_ui("SYSTEM")
             self.categories.add("SYSTEM")

    def save_data(self):
        clean = [{"name": i["name"], "current": i["current"], "expected": i["expected"], "category": i["category"]} for i in self.items]
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f: json.dump(clean, f, indent=4)
        except Exception as e: print(e)

if __name__ == "__main__":
    root = tk.Tk()
    app = ChecklistApp(root)
    root.mainloop()

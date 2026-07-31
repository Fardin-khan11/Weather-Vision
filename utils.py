import tkinter as tk
import ttkbootstrap as ttk
from PIL import Image, ImageTk
import os
from constants import ASSETS_DIR

def load_icon(name, size=(24, 24)):
    path = os.path.join(ASSETS_DIR, f"{name}.png")
    if not os.path.exists(path):
        img = Image.new('RGBA', size, (255, 255, 255, 0))
        return ImageTk.PhotoImage(img)
    try:
        img = Image.open(path).resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception:
        return None

def create_scrollable_frame(parent, orient="vertical"):
    canvas = ttk.Canvas(parent, highlightthickness=0)
    
    if orient == "vertical":
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        
        def on_canvas_configure(event):
            canvas.itemconfig(canvas_window, width=event.width)
            
        canvas.bind("<Configure>", on_canvas_configure)
        
        def _on_mousewheel(event):
            widget = parent.winfo_containing(event.x_root, event.y_root)
            if widget:
                current = widget
                while current:
                    if current == canvas:
                        if event.delta:
                            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
                        else:
                            if event.num == 4:
                                canvas.yview_scroll(-1, "units")
                            elif event.num == 5:
                                canvas.yview_scroll(1, "units")
                        break
                    current = current.master

        parent.winfo_toplevel().bind("<MouseWheel>", _on_mousewheel, add="+")
        parent.winfo_toplevel().bind("<Button-4>", _on_mousewheel, add="+")
        parent.winfo_toplevel().bind("<Button-5>", _on_mousewheel, add="+")

    else:
        scrollbar = ttk.Scrollbar(parent, orient="horizontal", command=canvas.xview)
        scrollable_frame = ttk.Frame(canvas)
        canvas.configure(xscrollcommand=scrollbar.set)
        scrollbar.pack(side="bottom", fill="x")
        canvas.pack(side="top", fill="both", expand=True)
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        
        def on_canvas_configure(event):
            canvas.itemconfig(canvas_window, height=event.height)
            
        canvas.bind("<Configure>", on_canvas_configure)
        
        def _on_shift_mousewheel(event):
            widget = parent.winfo_containing(event.x_root, event.y_root)
            if widget:
                current = widget
                while current:
                    if current == canvas:
                        if event.delta:
                            canvas.xview_scroll(int(-1*(event.delta/120)), "units")
                        else:
                            if event.num == 4:
                                canvas.xview_scroll(-1, "units")
                            elif event.num == 5:
                                canvas.xview_scroll(1, "units")
                        break
                    current = current.master
                    
        parent.winfo_toplevel().bind("<Shift-MouseWheel>", _on_shift_mousewheel, add="+")
        # Also bind regular MouseWheel for the horizontal scroll if hovering directly over it
        parent.winfo_toplevel().bind("<MouseWheel>", _on_shift_mousewheel, add="+")
        parent.winfo_toplevel().bind("<Button-4>", _on_shift_mousewheel, add="+")
        parent.winfo_toplevel().bind("<Button-5>", _on_shift_mousewheel, add="+")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    return scrollable_frame, canvas

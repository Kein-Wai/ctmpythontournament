import tkinter as tk


class ScrollFrame(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent)  # create a frame (self)

        self.canvas = tk.Canvas(
            self, borderwidth=0, background="#ffffff"
        )  # Canvas to scroll
        self.viewPort = tk.Frame(
            self.canvas, background="#ffffff"
        )  # This frame will hold the child widgets
        self.vsb = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(
            yscrollcommand=self.vsb.set
        )  # Attach scrollbar action to scroll of canvas

        self.vsb.pack(
            side="right", fill="y"
        )  # Pack scrollbar to right - change as needed
        self.canvas.pack(
            side="left", fill="both", expand=True
        )  # Pack canvas to left and expand to fill - change as needed
        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.viewPort,
            anchor="nw",
            tags="self.viewPort",
        )  # Add view port frame to canvas

        self.viewPort.bind("<Configure>", self.onFrameConfigure)
        self.canvas.bind("<Configure>", self.onCanvasConfigure)
        self.first = True
        self.onFrameConfigure(None)  # Initial stretch on render

    def onFrameConfigure(self, event):
        """Reset the scroll region to encompass the inner frame"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def onCanvasConfigure(self, event):
        """Reset the canvas window to encompass inner frame when required"""
        canvas_width = event.width
        self.canvas.itemconfig(self.canvas_window, width=canvas_width)

    def on_mousewheel(self, event):
        """Allows the mousewheel to control the scrollbar"""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def bnd_mousewheel(self):
        """Binds the mousewheel to the scrollbar"""
        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

    def unbnd_mousewheel(self):
        """Unbinds the mousewheel from the scrollbar"""
        self.canvas.unbind_all("<MouseWheel>")

    def delete_all(self):
        """Removes all widgets from the viewPort, only works if grid was used"""
        children = self.viewPort.winfo_children()
        for child in children:
            child.grid_remove()

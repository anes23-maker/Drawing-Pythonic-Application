import tkinter as tk
from tkinter import colorchooser  

# drawing app class
class DrawingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pythonic Paint")  # window title

        # create the drawing area
        self.canvas = tk.Canvas(root, bg="white", width=900, height=500)
        self.canvas.pack()

        # default brush settings
        self.color = "black"   
        self.brush_size = 3    

        # store previous mouse position for smooth drawing
        self.last_x = None
        self.last_y = None

        # detects left mouse click to start drawing
        self.canvas.bind("<Button-1>", self.start_paint)

        # detects mouse movement while holding left click to draw
        self.canvas.bind("<B1-Motion>", self.paint)

        # frame to hold control buttons and slider
        self.controls_frame = tk.Frame(root)
        self.controls_frame.pack()

        # button to clear the canvas
        self.clear_button = tk.Button(
            self.controls_frame,
            text="Clear",
            command=self.clear_canvas
        )
        self.clear_button.pack(side=tk.LEFT)

        # button to open color picker dialog
        self.color_button = tk.Button(
            self.controls_frame,
            text="Color",
            command=self.choose_color
        )
        self.color_button.pack(side=tk.LEFT)

        # slider to change brush size
        self.size_slider = tk.Scale(
            self.controls_frame,
            from_=1,
            to=20,
            orient=tk.HORIZONTAL,
            command=self.change_brush_size
        )
        self.size_slider.set(self.brush_size)
        self.size_slider.pack(side=tk.LEFT)

    # called when the user clicks on the canvas
    def start_paint(self, event):
        # save starting position of the mouse
        self.last_x = event.x
        self.last_y = event.y

    # called when the mouse moves while left button is pressed
    def paint(self, event):
        if self.last_x is not None and self.last_y is not None:
            # draw a line from previous point to current point
            self.canvas.create_line(
                self.last_x,
                self.last_y,
                event.x,
                event.y,
                fill=self.color,        
                width=self.brush_size,  
                capstyle=tk.ROUND       
            )
        # update last position for smooth drawing
        self.last_x = event.x
        self.last_y = event.y

    # clear all drawings from the canvas
    def clear_canvas(self):
        self.canvas.delete("all")

    # open a color picker and update brush color
    def choose_color(self):
        color = colorchooser.askcolor(color=self.color)[1]
        if color:
            self.color = color

    # update brush size from slider value
    def change_brush_size(self, size):
        self.brush_size = int(size)

if __name__ == "__main__":
    root = tk.Tk()         
    DrawingApp(root)       
    root.mainloop()        
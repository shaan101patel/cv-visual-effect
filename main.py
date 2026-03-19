import tkinter as tk
import time

# ---------- CONFIG ----------
BOX_COLOR = "#00FF00"   # neon green
BOX_THICKNESS = 3       # line width
REFRESH_MS = 30         # ~33 fps

# Define some bounding boxes as (x1, y1, x2, y2) in screen coordinates.
# You can tweak these to match the region where your subject appears.
# For example, three boxes across the middle of the screen.
BOXES = [
    ("PERSON", 0.2, 0.3, 0.4, 0.7),   # (label, x1%, y1%, x2%, y2%)
    ("PHONE",  0.45, 0.4, 0.55, 0.6),
    ("LAPTOP", 0.6, 0.3, 0.85, 0.7),
]

LABEL_BG = "#000000"
LABEL_FG = "#00FF00"
LABEL_FONT = ("Courier", 10)

class OverlayApp:
    def __init__(self, root):
        self.root = root
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)  # no window frame

        # Full screen size
        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        # Make window full screen and transparent background
        self.root.geometry(f"{self.screen_w}x{self.screen_h}+0+0")

        # On Windows, set a transparent color key so background is invisible.
        # On macOS/Linux, this may behave slightly differently.
        self.root.config(bg="black")
        try:
            self.root.wm_attributes("-transparentcolor", "black")
        except tk.TclError:
            # Fallback: low-opacity window if transparentcolor not supported
            self.root.attributes("-alpha", 0.3)

        # Canvas covers entire screen
        self.canvas = tk.Canvas(self.root,
                                width=self.screen_w,
                                height=self.screen_h,
                                highlightthickness=0,
                                bg="black")
        self.canvas.pack(fill="both", expand=True)

        # Allow closing with ESC
        self.root.bind("<Escape>", lambda e: self.root.destroy())

        # Precompute pixel coordinates for boxes
        self.pixel_boxes = []
        for label, x1p, y1p, x2p, y2p in BOXES:
            x1 = int(self.screen_w * x1p)
            y1 = int(self.screen_h * y1p)
            x2 = int(self.screen_w * x2p)
            y2 = int(self.screen_h * y2p)
            self.pixel_boxes.append((label, x1, y1, x2, y2))

        self.last_time = time.time()
        self.animate()

    def draw_boxes(self):
        # Clear previous drawings
        self.canvas.delete("all")

        for label, x1, y1, x2, y2 in self.pixel_boxes:
            # Draw rectangle (bounding box)
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline=BOX_COLOR,
                width=BOX_THICKNESS
            )

            # Label background
            label_pad_x = 4
            label_pad_y = 2
            text = label

            # Rough text size estimate for background box
            # (Tkinter can't easily pre-measure without extra calls, so we fudge.)
            text_width = 8 * len(text)
            text_height = 14

            bg_x1 = x1
            bg_y1 = y1 - text_height - 4
            bg_x2 = x1 + text_width + 2 * label_pad_x
            bg_y2 = y1

            self.canvas.create_rectangle(
                bg_x1, bg_y1, bg_x2, bg_y2,
                fill=LABEL_BG,
                outline=LABEL_BG
            )

            # Label text
            self.canvas.create_text(
                bg_x1 + label_pad_x,
                bg_y1 + text_height / 2,
                text=text,
                fill=LABEL_FG,
                font=LABEL_FONT,
                anchor="w"
            )

    def animate(self):
        # If you want subtle motion (like boxes pulsing or sliding),
        # you can modify self.pixel_boxes here before drawing.
        self.draw_boxes()
        self.root.after(REFRESH_MS, self.animate)


def main():
    root = tk.Tk()
    app = OverlayApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
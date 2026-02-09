#!/usr/bin/env python3
import os
import sys
import tkinter as tk
from tkinter import messagebox

from PIL import Image, ImageTk

SUPPORTED_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tif", ".tiff", ".webp"}


def is_image_file(path: str) -> bool:
    return os.path.splitext(path.lower())[1] in SUPPORTED_EXTS


def gather_paths(argv):
    out = []
    for p in argv:
        p = os.path.expanduser(p)
        if os.path.isdir(p):
            for name in sorted(os.listdir(p)):
                fp = os.path.join(p, name)
                if os.path.isfile(fp) and is_image_file(fp):
                    out.append(os.path.abspath(fp))
        else:
            if os.path.isfile(p) and is_image_file(p):
                out.append(os.path.abspath(p))
    # de-dupe preserving order
    seen = set()
    deduped = []
    for p in out:
        if p not in seen:
            seen.add(p)
            deduped.append(p)
    return deduped


class ImageViewer(tk.Tk):
    def __init__(self, paths):
        super().__init__()
        self.paths = paths
        self.idx = 0
        self._photo = None  # keep a reference to prevent GC

        self.title("Image Viewer")
        self.configure(bg="black")

        self.img_label = tk.Label(self, bg="black")
        self.img_label.pack(padx=8, pady=(8, 4))

        self.info_label = tk.Label(
            self,
            text="",
            fg="white",
            bg="black",
            font=("TkDefaultFont", 11),
            anchor="w",
            justify="left",
        )
        self.info_label.pack(fill="x", padx=8, pady=(0, 8))

        # Key bindings
        self.bind("<space>", lambda e: self.next_image())
        self.bind("<BackSpace>", lambda e: self.prev_image())
        self.bind("<Delete>", lambda e: self.delete_image())
        self.bind("<Escape>", lambda e: self.destroy())

        if not self.paths:
            messagebox.showerror("No images", "No supported image files found.")
            self.destroy()
            return

        self.show_current()

    def show_current(self):
        path = self.paths[self.idx]
        try:
            img = Image.open(path)
            w, h = img.size
            self._photo = ImageTk.PhotoImage(img)  # native resolution
            self.img_label.configure(image=self._photo)

            self.title(f"{os.path.basename(path)} ({self.idx+1}/{len(self.paths)})")

            delete_mode = "Trash" if HAVE_TRASH else "Delete permanently"
            self.info_label.configure(
                text=(
                    f"{path}\n"
                    f"Resolution: {w}×{h}px\n"
                    f"Keys: Space=Next  Backspace=Prev  Delete={delete_mode}  Esc=Quit"
                )
            )

            # Resize window to fit image + info (but don't force it smaller than a minimum)
            self.update_idletasks()
            info_h = self.info_label.winfo_reqheight() + 24
            win_w = max(300, w + 16)
            win_h = max(200, h + info_h)
            self.geometry(f"{win_w}x{win_h}")

        except Exception as ex:
            messagebox.showerror("Error", f"Failed to open:\n{path}\n\n{ex}")
            # Skip bad file
            self.remove_current(skip_show=True)
            if self.paths:
                self.show_current()
            else:
                self.destroy()

    def next_image(self):
        if not self.paths:
            return
        self.idx = (self.idx + 1) % len(self.paths)
        self.show_current()

    def prev_image(self):
        if not self.paths:
            return
        self.idx = (self.idx - 1) % len(self.paths)
        self.show_current()

    def remove_current(self, skip_show=False):
        """Remove current path from list (after delete or error)."""
        if not self.paths:
            return
        self.paths.pop(self.idx)
        if self.paths:
            self.idx %= len(self.paths)
            if not skip_show:
                self.show_current()
        else:
            messagebox.showinfo("Done", "No images left.")
            self.destroy()

    def delete_image(self):
        if not self.paths:
            return
        path = self.paths[self.idx]
        mode = "move to Trash" if HAVE_TRASH else "delete permanently"
        if not messagebox.askyesno("Delete image?", f"Really {mode}?\n\n{path}"):
            return

        try:
            os.remove(path)
        except Exception as ex:
            messagebox.showerror("Delete failed", f"Could not delete:\n{path}\n\n{ex}")
            return

        self.remove_current()


def main():
    paths = gather_paths(sys.argv[1:])
    app = ImageViewer(paths)
    app.mainloop()


if __name__ == "__main__":
    # Requires: pip install pillow
    main()

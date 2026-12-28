import tkinter as tk
from tkinter import messagebox
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
import threading
import queue
import math

# Application colors
BLACK = "#0A0A0A"
GREEN = "#39FF14"
WHITE = "#FFFFFF"
DARK = "#1A1A1A"
RED = "#FF5555"

# Geocoding
geolocator = Nominatim(user_agent="yaw_geolocator_desktop_v3")

geocode = RateLimiter(
    geolocator.geocode,
    min_delay_seconds=1.1,
    max_retries=1,
    swallow_exceptions=False
)

# Application state
address_rows = []
results_queue = queue.Queue()
searching = False
spinner_angle = 0


def update_scroll_region(event=None):
    """Update the scrollable area."""
    address_canvas.configure(
        scrollregion=address_canvas.bbox("all")
    )


def resize_address_frame(event):
    """Keep address fields aligned with canvas width."""
    address_canvas.itemconfigure(
        address_window,
        width=event.width
    )


def refresh_location_numbers():
    """Renumber visible location fields."""
    for index, row in enumerate(address_rows, 1):
        row["label"].config(text=f"{index}.")


def add_location():
    """Add a new location field."""
    if searching:
        return

    row_frame = tk.Frame(address_frame, bg=BLACK)
    row_frame.pack(fill="x", padx=8, pady=5)

    number_label = tk.Label(
        row_frame,
        text="",
        fg=GREEN,
        bg=BLACK,
        font=("Consolas", 11),
        width=4
    )
    number_label.pack(side="left")

    entry = tk.Entry(
        row_frame,
        font=("Consolas", 11),
        bg=DARK,
        fg=WHITE,
        insertbackground=GREEN
    )
    entry.pack(side="left", fill="x", expand=True, padx=5)

    row = {
        "frame": row_frame,
        "label": number_label,
        "entry": entry,
        "button": None
    }

    remove_button = tk.Button(
        row_frame,
        text="REMOVE",
        bg="#333333",
        fg=RED,
        font=("Consolas", 9, "bold"),
        command=lambda: remove_location(row)
    )
    remove_button.pack(side="right", padx=5)

    row["button"] = remove_button
    address_rows.append(row)

    refresh_location_numbers()
    update_scroll_region()

    # Automatically scroll to the newest field
    root.after_idle(
        lambda: address_canvas.yview_moveto(1.0)
    )


def remove_location(row):
    """Remove one location field."""
    if searching:
        return

    if len(address_rows) <= 2:
        messagebox.showinfo(
            "Minimum Locations",
            "Keep at least two location fields."
        )
        return

    row["frame"].destroy()
    address_rows.remove(row)

    refresh_location_numbers()
    update_scroll_region()


def show_results(text):
    """Display text in the results panel."""
    results.config(state="normal")
    results.delete("1.0", tk.END)
    results.insert(tk.END, text)
    results.config(state="disabled")


def clear_all():
    """Reset locations and results."""
    if searching:
        return

    for row in address_rows:
        row["frame"].destroy()

    address_rows.clear()

    add_location()
    add_location()

    show_results("[ SYSTEM READY ]")
    status.config(text="[ SYSTEM READY ]")


def on_mousewheel(event):
    """Scroll the address list with the mouse wheel."""
    if event.delta:
        address_canvas.yview_scroll(
            -1 if event.delta > 0 else 1,
            "units"
        )


def animate_spinner():
    """Draw a rotating neon-green loading indicator."""
    global spinner_angle

    if not searching:
        spinner_canvas.delete("all")
        return

    spinner_canvas.delete("all")

    for i in range(12):
        angle = math.radians(spinner_angle + i * 30)

        x1 = 45 + math.cos(angle) * 18
        y1 = 45 + math.sin(angle) * 18

        x2 = 45 + math.cos(angle) * 30
        y2 = 45 + math.sin(angle) * 30

        color = GREEN if i < 4 else "#145214"

        spinner_canvas.create_line(
            x1, y1, x2, y2,
            fill=color,
            width=4
        )

    spinner_angle = (spinner_angle + 30) % 360

    root.after(90, animate_spinner)


def process_locations(addresses):
    """Geocode addresses in a background thread."""
    output = []
    coordinates = []

    for index, address in enumerate(addresses, 1):
        try:
            location = geocode(address, timeout=10)

            if location:
                lat = location.latitude
                lng = location.longitude

                coordinates.append((lat, lng))

                output.append(
                    f"LOCATION {index}\n"
                    f"Address: {location.address}\n"
                    f"Latitude: {lat:.6f}\n"
                    f"Longitude: {lng:.6f}\n"
                )
            else:
                output.append(
                    f"LOCATION {index}: Not found: {address}\n"
                )

        except Exception as error:
            output.append(
                f"LOCATION {index}: Search failed: "
                f"{type(error).__name__}: {error}\n"
            )

    if len(coordinates) >= 2:
        avg_lat = sum(p[0] for p in coordinates) / len(coordinates)
        avg_lng = sum(p[1] for p in coordinates) / len(coordinates)

        output.append(
            "\n===== COMMON GEOGRAPHIC POINT =====\n"
            f"Latitude: {avg_lat:.6f}\n"
            f"Longitude: {avg_lng:.6f}\n"
            f"Based on {len(coordinates)} valid locations.\n"
        )
    else:
        output.append(
            "\nAt least two valid locations are required."
        )

    results_queue.put("\n".join(output))


def check_results():
    """Collect completed search results."""
    global searching

    try:
        text = results_queue.get_nowait()
    except queue.Empty:
        if searching:
            root.after(100, check_results)
        return

    searching = False

    show_results(text)
    status.config(text="[ SCAN COMPLETE ]")

    search_button.config(state="normal")
    add_button.config(state="normal")
    clear_button.config(state="normal")

    for row in address_rows:
        row["button"].config(state="normal")


def start_search():
    """Start location processing."""
    global searching

    if searching:
        return

    addresses = [
        row["entry"].get().strip()
        for row in address_rows
        if row["entry"].get().strip()
    ]

    if len(addresses) < 2:
        messagebox.showwarning(
            "Missing Locations",
            "Enter at least two locations."
        )
        return

    searching = True

    show_results("Processing locations. Please wait...")
    status.config(text="[ SCANNING LOCATIONS... ]")

    search_button.config(state="disabled")
    add_button.config(state="disabled")
    clear_button.config(state="disabled")

    for row in address_rows:
        row["button"].config(state="disabled")

    animate_spinner()

    worker = threading.Thread(
        target=process_locations,
        args=(addresses,),
        daemon=True
    )
    worker.start()

    root.after(100, check_results)


# ==========================
# MAIN APPLICATION WINDOW
# ==========================

root = tk.Tk()
root.title("GeoLocator - Yaw Owusu-Manu")
root.geometry("800x760")
root.minsize(560, 580)
root.configure(bg=BLACK)

title = tk.Label(
    root,
    text="GEOLOCATOR",
    font=("Consolas", 26, "bold"),
    fg=GREEN,
    bg=BLACK
)
title.pack(pady=10)

subtitle = tk.Label(
    root,
    text="Multi-Location Common Point Finder",
    font=("Consolas", 11),
    fg=WHITE,
    bg=BLACK
)
subtitle.pack(pady=3)

section_label = tk.Label(
    root,
    text="ENTER LOCATIONS",
    fg=GREEN,
    bg=BLACK,
    font=("Consolas", 12, "bold")
)
section_label.pack(pady=(15, 5))

# ==========================
# SCROLLABLE ADDRESS SECTION
# ==========================

scroll_container = tk.Frame(root, bg=BLACK)
scroll_container.pack(
    fill="x",
    padx=25,
    pady=5
)

address_canvas = tk.Canvas(
    scroll_container,
    height=200,
    bg=BLACK,
    highlightthickness=1,
    highlightbackground="#145214"
)
address_canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(
    scroll_container,
    orient="vertical",
    command=address_canvas.yview
)
scrollbar.pack(side="right", fill="y")

address_canvas.configure(
    yscrollcommand=scrollbar.set
)

address_frame = tk.Frame(address_canvas, bg=BLACK)

address_window = address_canvas.create_window(
    (0, 0),
    window=address_frame,
    anchor="nw"
)

address_frame.bind(
    "<Configure>",
    update_scroll_region
)

address_canvas.bind(
    "<Configure>",
    resize_address_frame
)

address_canvas.bind(
    "<MouseWheel>",
    on_mousewheel
)

# Starting location fields
add_location()
add_location()

# ==========================
# CONTROL BUTTONS
# ==========================

add_button = tk.Button(
    root,
    text="+ ADD ANOTHER LOCATION",
    command=add_location,
    bg=DARK,
    fg=GREEN,
    font=("Consolas", 11, "bold")
)
add_button.pack(pady=5)

search_button = tk.Button(
    root,
    text="FIND MIDDLE POINT",
    command=start_search,
    bg=GREEN,
    fg="black",
    font=("Consolas", 12, "bold")
)
search_button.pack(pady=7)

clear_button = tk.Button(
    root,
    text="CLEAR ALL",
    command=clear_all,
    bg="#333333",
    fg=WHITE,
    font=("Consolas", 11)
)
clear_button.pack(pady=5)

# ==========================
# LOADING ANIMATION
# ==========================

spinner_canvas = tk.Canvas(
    root,
    width=90,
    height=90,
    bg=BLACK,
    highlightthickness=0
)
spinner_canvas.pack(pady=3)

status = tk.Label(
    root,
    text="[ SYSTEM READY ]",
    fg=GREEN,
    bg=BLACK,
    font=("Consolas", 11, "bold")
)
status.pack()

# ==========================
# RESULTS PANEL
# ==========================

results = tk.Text(
    root,
    height=12,
    width=75,
    bg=DARK,
    fg=GREEN,
    font=("Consolas", 10),
    wrap="word"
)
results.pack(
    pady=12,
    padx=15,
    fill="both",
    expand=True
)

show_results("[ SYSTEM READY ]")

root.mainloop()

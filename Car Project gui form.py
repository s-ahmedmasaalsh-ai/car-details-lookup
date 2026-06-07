import tkinter as tk
from PIL import Image, ImageTk
import os

# =============================================================
#  CAR DETAILS LOOKUP — Ahmed Samir Masaalsh
#  A GUI application to browse and display car specifications
#  across 5 major brands: Mercedes, BMW, Audi, Chevrolet, Toyota
# =============================================================

# Order of cars:
# Mercedes: C180, E300, W140, SLR McLaren, G-Class
# BMW:      340i, X5 G05, E36, i8, M3
# Audi:     A3, Q3, Quattro, A8, R8
# Chevy:    Caprice, Impala, Tahoe, Silverado, Camaro
# Toyota:   Corolla, Fortuner, Camry, Land Cruiser, Supra

# ── Data ──────────────────────────────────────────────────────

# Approximate Base Price (USD) — original MSRP for vintage models
prices_usd = [
    45000, 63000, 87500, 455000, 143000,   # Mercedes  0–4
    59600, 67500, 32000, 147500,  84000,   # BMW       5–9
    36000, 38000, 35000,  91000, 160000,   # Audi     10–14
    24500, 32500, 58000,  48000,  44000,   # Chevrolet15–19
    23000, 45000, 30000,  57000,  56000,   # Toyota   20–24
]

# Horsepower (HP)
horse_power = [
    170, 255, 315, 617, 416,   # Mercedes  0–4
    382, 375, 189, 369, 503,   # BMW       5–9
    201, 228, 197, 335, 602,   # Audi     10–14
    260, 305, 355, 310, 455,   # Chevrolet15–19
    169, 201, 225, 326, 382,   # Toyota   20–24
]

# Top Speed (km/h)
top_speed_kmh = [
    225, 250, 250, 334, 210,   # Mercedes  0–4
    250, 240, 233, 250, 290,   # BMW       5–9
    209, 210, 220, 250, 331,   # Audi     10–14
    225, 240, 180, 180, 290,   # Chevrolet15–19
    190, 180, 190, 170, 250,   # Toyota   20–24
]

# Model Year
model_years = [
    2025, 2024, 1995, 2005, 2024,   # Mercedes  0–4
    2024, 2024, 1995, 2019, 2024,   # BMW       5–9
    2024, 2024, 1985, 2024, 2023,   # Audi     10–14
    1996, 2020, 2024, 2024, 2024,   # Chevrolet15–19
    2024, 2024, 2025, 2024, 2024,   # Toyota   20–24
]

# Curb Weight (kg)
weights_kg = [
    1625, 1850, 2000, 1750, 2485,   # Mercedes  0–4
    1750, 2240, 1360, 1535, 1730,   # BMW       5–9
    1535, 1770, 1300, 2120, 1595,   # Audi     10–14
    1840, 1715, 2480, 2200, 1680,   # Chevrolet15–19
    1340, 2135, 1580, 2285, 1540,   # Toyota   20–24
]

# ── Car names ─────────────────────────────────────────────────

mcars = ["Mercedes C180", "Mercedes E300", "Mercedes W140 (S500)",
         "Mercedes SLR McLaren", "Mercedes G-Class (G550)"]
bcars = ["BMW M340i", "BMW X5 (G05)", "BMW E36 (325i)", "BMW i8", "BMW M3 (Comp)"]
acars = ["Audi A3", "Audi Q3", "Audi Quattro", "Audi A8", "Audi R8"]
ccars = ["Chevrolet Caprice (Classic)", "Chevrolet Impala", "Chevrolet Tahoe",
         "Chevrolet Silverado 1500", "Chevrolet Camaro SS"]
tcars = ["Toyota Corolla", "Toyota Fortuner", "Toyota Camry",
         "Toyota Land Cruiser", "Toyota Supra"]

brands     = ["Mercedes", "BMW", "Audi", "Chevrolet", "Toyota"]
cars       = [mcars, bcars, acars, ccars, tcars]

# Build specs lists automatically — no more manual index typing
carsdetails = [
    [[prices_usd[b*5+m], horse_power[b*5+m], top_speed_kmh[b*5+m],
      model_years[b*5+m], weights_kg[b*5+m]] for m in range(5)]
    for b in range(5)
]

# ── Image helpers ─────────────────────────────────────────────

# Place your images in an "images/" folder next to this script.
# Each image should be named exactly like the car, e.g.:
#   images/Mercedes C180.jpg   or   images/Mercedes C180.png
# If no image is found, a placeholder text is shown instead.

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

def get_image_path(car_name: str) -> str | None:
    """Return the image path for a car if it exists, otherwise None."""
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        path = os.path.join(IMAGES_DIR, car_name + ext)
        if os.path.isfile(path):
            return path
    return None

# ── GUI setup ─────────────────────────────────────────────────

root = tk.Tk()
root.title("Car Details Lookup")
root.geometry("800x600")
root.resizable(True, True)
root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(0, weight=1)

# Frames
main_menu   = tk.Frame(root, bg="#2b2b2b")
start_page  = tk.Frame(root, bg="#f5f5f5")
detail_frame = tk.Frame(root, bg="#f5f5f5")

brand_frames = [tk.Frame(root, bg="#f5f5f5") for _ in brands]

ALL_FRAMES = (main_menu, start_page, detail_frame, *brand_frames)

# Navigation state
prevframe    = None
current_frame = None

def show(frame):
    global prevframe, current_frame
    if current_frame is not None:
        prevframe = current_frame
    for f in ALL_FRAMES:
        f.grid_forget()
    frame.grid(row=0, column=0, sticky="nsew")
    frame.grid_columnconfigure(0, weight=1)
    current_frame = frame

# ── Back button (always visible at the bottom) ────────────────

back_button = tk.Button(
    root, text="◀  Back", bg="#555", fg="white",
    font=("Arial", 11), relief="flat", padx=10,
    command=lambda: show(prevframe if prevframe else main_menu)
)
back_button.grid(row=1, column=0, pady=8, sticky="sw", padx=10)

# ── Detail page ───────────────────────────────────────────────

detail_frame.grid_columnconfigure(0, weight=1)

detail_title = tk.Label(detail_frame, text="", font=("Arial", 20, "bold"),
                        bg="#f5f5f5", fg="#1a1a1a")
detail_title.grid(row=0, column=0, pady=(20, 5))

detail_specs = tk.Label(detail_frame, text="", font=("Arial", 13),
                        justify="left", bg="#f5f5f5", fg="#333333")
detail_specs.grid(row=1, column=0, pady=10, padx=30, sticky="w")

detail_image_label = tk.Label(detail_frame, bg="#f5f5f5")
detail_image_label.grid(row=2, column=0, pady=10)


def show_details(name, specs):
    price, hp, top_speed, year, weight = specs

    specs_text = (
        f"💰  Price:        ${price:,}\n"
        f"⚡  Horsepower:   {hp} hp\n"
        f"🏎  Top Speed:    {top_speed} km/h\n"
        f"📅  Model Year:   {year}\n"
        f"⚖️  Weight:       {weight} kg"
    )
    detail_title.config(text=name)
    detail_specs.config(text=specs_text)

    image_path = get_image_path(name)
    if image_path:
        try:
            img   = Image.open(image_path).resize((420, 220))
            photo = ImageTk.PhotoImage(img)
            detail_image_label.config(image=photo, text="")
            detail_image_label.image = photo
        except Exception:
            detail_image_label.config(image="", text="(could not load image)")
            detail_image_label.image = None
    else:
        detail_image_label.config(image="", text="[ No image available ]",
                                  font=("Arial", 11, "italic"), fg="#888")
        detail_image_label.image = None

    show(detail_frame)

# ── Main menu ─────────────────────────────────────────────────

for i in range(3):
    main_menu.grid_rowconfigure(i, weight=1)
main_menu.grid_columnconfigure(0, weight=1)

tk.Label(main_menu, text="🚗  Car Details Lookup",
         font=("Arial", 22, "bold"), bg="#2b2b2b", fg="white"
         ).grid(row=0, column=0, pady=(40, 10))

tk.Button(main_menu, text="Start", width=30, height=3,
          font=("Arial", 14, "bold"), bg="#4a90d9", fg="white",
          relief="flat", command=lambda: show(start_page)
          ).grid(row=1, column=0, pady=15)

tk.Button(main_menu, text="Exit", width=30, height=3,
          font=("Arial", 14, "bold"), bg="#e05c5c", fg="white",
          relief="flat", command=root.destroy
          ).grid(row=2, column=0, pady=15)

# ── Brand selection page ──────────────────────────────────────

tk.Label(start_page, text="Choose a Brand", font=("Arial", 18, "bold"),
         bg="#f5f5f5").grid(row=0, column=0, pady=30)

for i, name in enumerate(brands):
    tk.Button(start_page, text=name, width=25, height=2,
              font=("Arial", 12), relief="flat", bg="#ddeeff",
              command=lambda f=brand_frames[i]: show(f)
              ).grid(row=i + 1, column=0, pady=6)

# ── Brand model pages ─────────────────────────────────────────

for i, (frame, model_list) in enumerate(zip(brand_frames, cars)):
    frame.grid_columnconfigure(0, weight=1)
    tk.Label(frame, text=f"{brands[i]} Models", font=("Arial", 18, "bold"),
             bg="#f5f5f5").grid(row=0, column=0, pady=25)
    for j, car in enumerate(model_list):
        specs = carsdetails[i][j]
        tk.Button(frame, text=car, width=30, height=1,
                  font=("Arial", 12), relief="flat", bg="#eaf4e8",
                  command=lambda n=car, s=specs: show_details(n, s)
                  ).grid(row=j + 1, column=0, pady=5)

# ── Launch ────────────────────────────────────────────────────

show(main_menu)
root.mainloop()



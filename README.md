# SAHU – Smart Services

> **SAHU – Smart Services, Simplified!**
> A colorful, 3D cartoon-inspired home-services booking platform built with **Python**, **Streamlit**, **Custom Components v2 (HTML/CSS/JS)**, **Plotly**, and **CSV persistence**.

---

## Overview

**SAHU – Smart Services** transforms a Python booking & CSV ledger system into an interactive cartoon-styled web application featuring an original robot mascot (**SAHU**), an animated 3D fantasy service city welcome screen, live Smart Price Calculator, real CSV booking history & safe cancellation modal, and a Plotly admin analytics dashboard.

### Supported Services

| ID | Service | Base Price | Additional Fee | Total Price |
|----|---------|------------|----------------|-------------|
| 1 | Home Cleaning | Rs. 2000 | Rs. 200 | Rs. 2200 |
| 2 | Plumbing | Rs. 1500 | Rs. 200 | Rs. 1700 |
| 3 | Electrician | Rs. 1800 | Rs. 200 | Rs. 2000 |
| 4 | AC Repair | Rs. 2500 | Rs. 200 | Rs. 2700 |
| 5 | Painting | Rs. 3000 | Rs. 200 | Rs. 3200 |

---

## Key Features

- **3D Cartoon Welcome Experience:** Full-screen animated gradient sky, drifting clouds, twinkling stars, fantasy service city skyline, floating service orbs, interactive **SAHU** robot mascot (Wave, Celebrate, Think, Welcome), and CTA navigation.
- **Original SAHU Robot Mascot:** Custom vector robot mascot with blinking eyes, floating physics, waving animations, and mood-based speech bubbles.
- **Home & Services Explorer:** Live keyword search, category pills (`Home Care`, `Repairs`, `Electrical`, `Cooling`, `Makeover`), animated service cards with custom SVG illustrations, and one-click **Book** shortcuts.
- **Booking System & Smart Price Calculator:** Real-time base price + `Rs. 200` fee calculation powered directly by `backend.py`, strict customer name/area validation, verified `bookings.csv` persistence, and an animated confirmation screen with celebration confetti.
- **Booking History & Safe Cancellation:** View all saved bookings from `bookings.csv`, filter records, export CSV, or cancel any booking with a modal confirmation dialog (`@st.dialog`).
- **Admin Analytics Dashboard:** Real-time KPI cards (Total Bookings, Total Revenue, Most Popular Service, Average Booking Value) plus interactive **Plotly** bar and donut charts.
- **Responsive Design:** Adapts cleanly across desktops, laptops, tablets, and mobile phones.

---

## Tech Stack

- **Backend:** Python 3, `csv`, `pathlib`
- **Web Framework:** Streamlit (`>=1.67.0`) with `st.navigation`, `st.dialog`, `st.grid`, and Custom Components v2 (`st.components.v2`)
- **Frontend Styling & Animations:** Custom CSS3 (`styles/style.css`), SVG illustrations, and JavaScript animations
- **Data & Charts:** Pandas & Plotly Express

---

## Installation & Running Locally

1. **Navigate to the project directory:**
   ```bash
   cd SAHU
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit web application:**
   ```bash
   streamlit run app.py
   ```

4. *(Optional)* **Run the original terminal CLI menu:**
   ```bash
   python backend.py
   ```

5. **Run automated tests:**
   ```bash
   python -m unittest discover -s tests -v
   ```

---

## Project Structure

```text
SAHU/
├── .streamlit/
│   └── config.toml           # Theme tokens, Google Fonts (Fredoka, Nunito), palettes
├── assets/
│   ├── backgrounds/
│   │   └── fantasy_city.svg  # Fantasy service city backdrop
│   ├── icons/
│   │   └── sahu_logo.svg     # Brand emblem
│   ├── images/               # Service cartoon SVG illustrations
│   │   ├── ac_repair.svg
│   │   ├── cleaning.svg
│   │   ├── electrician.svg
│   │   ├── painting.svg
│   │   └── plumbing.svg
│   ├── mascot/
│   │   └── sahu_mascot.svg   # Original SAHU robot mascot SVG
│   └── screenshots/          # Captured UI screenshots for README showcase
├── components/
│   ├── booking.py            # Booking form, Smart Price Calculator & confirmation
│   ├── dashboard.py          # Admin KPIs & Plotly charts
│   ├── header.py             # Brand header, CSS loader & footer
│   ├── history.py            # Saved bookings list & modal cancellation
│   ├── mascot.py             # Multi-mood animated SAHU mascot renderer
│   ├── services.py           # Home & Services catalog, search & filters
│   └── welcome.py            # Full-screen 3D cartoon Welcome experience (CCv2)
├── styles/
│   └── style.css             # Glassmorphism, 3D shadows, keyframes & mobile rules
├── tests/
│   ├── test_app.py           # Streamlit AppTest integration tests
│   └── test_backend.py       # Backend unit tests
├── app.py                    # Main Streamlit entry point & navigation
├── backend.py                # Modularized SAHU Python backend & CLI
├── bookings.csv              # Real CSV booking storage
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

---

## Screenshots

> Save your captured screenshots inside `assets/screenshots/` using the placeholder filenames below so GitHub renders them automatically:

### 1. 3D Cartoon Welcome Screen
![Welcome Screen](assets/screenshots/01_welcome_screen.png)

### 2. Home & Services Catalog
![Home and Services](assets/screenshots/02_home_services.png)

### 3. Booking Form & Smart Price Calculator
![Booking and Smart Price Calculator](assets/screenshots/03_booking_calculator.png)

### 4. Booking History & Safe Cancellation
![Booking History](assets/screenshots/04_booking_history.png)

### 5. Admin Analytics Dashboard
![Admin Dashboard](assets/screenshots/05_admin_dashboard.png)

---

## Credits

- Original SAHU Smart Services Python backend logic designed for the SAHU project (`SAHU_Project.ipynb`).
- Web UI, 3D cartoon CSS/SVG assets, Streamlit architecture, and test suite developed with AI engineering assistance.

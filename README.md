# 🌍 Update GeoLocator documentation for v1.0 beta

### Multi-Location Geographic Midpoint Finder

**Developed by Yaw Owusu-Manu**

GeoLocator is a Python desktop application designed to help users
find an approximate common geographic point between multiple locations.

Users can enter two or more addresses, retrieve geographic coordinates,
and calculate a central point based on the entered locations.

The application features a black-and-neon-green graphical interface
inspired by classic computer terminals.

---

## 🚀 Features

- Interactive desktop GUI built with Tkinter
- Multiple address input fields
- Add and remove locations dynamically
- Scrollable location list
- Address-to-coordinate conversion
- Latitude and longitude display
- Geographic midpoint calculation
- Animated neon-green loading indicator
- Background processing during location searches
- Clear All functionality
- Error handling for unsuccessful searches

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Tkinter | Graphical user interface |
| Geopy | Geographic coordinate lookup |
| Nominatim | OpenStreetMap geocoding service |
| Threading | Background processing |
| Queue | Communication between background processing and GUI |

---

## 📋 Requirements

- Python 3.10 or newer recommended
- Internet connection
- Geopy Python package
- Tkinter support

---

## 💻 Installation

### 1. Download the project

Download the repository as a ZIP file from GitHub and extract it.

Alternatively, clone the repository:

    git clone https://github.com/YawOManu/GeoLocator-app.git

### 2. Install dependencies

Open a terminal in the project folder and run:

    python -m pip install geopy

### 3. Launch GeoLocator

Run:

    python geolocator_gui.py

A desktop window should open.

---

## 📍 How to Use

1. Launch GeoLocator.
2. Enter at least two locations.
3. Click "+ ADD ANOTHER LOCATION" to enter additional addresses.
4. Click "FIND MIDDLE POINT".
5. Wait while GeoLocator retrieves geographic coordinates.
6. Review the coordinates and calculated common geographic point.
7. Use "REMOVE" to delete individual location fields.
8. Use "CLEAR ALL" to reset the application.

---

## 🧮 How the Midpoint Is Calculated

GeoLocator retrieves latitude and longitude coordinates for each
successfully resolved location.

It then calculates the arithmetic average of the valid coordinates.

Average Latitude = Sum of Latitudes / Number of Valid Locations

Average Longitude = Sum of Longitudes / Number of Valid Locations

The resulting coordinates represent an approximate geographic
central point.

**Important:** This calculation does not account for driving
distances, public transportation, geographic obstacles, or travel time.

The calculated point may not be an accessible meeting location.

---

## 🔒 Privacy and Usage

GeoLocator sends entered addresses to the Nominatim geocoding service
to retrieve coordinates.

Users should avoid entering sensitive or private location information.

The application uses request rate limiting to reduce the frequency
of requests to the public geocoding service.

---

## 🔮 Future Improvements

Planned enhancements include:

- Interactive map visualization
- Nearby meeting-place suggestions
- Travel-distance comparisons
- Improved location search accuracy
- CSV export from the graphical interface
- Windows executable packaging
- Additional interface customization

These features are planned and are not yet implemented.

---

## 👨‍💻 Developer

**Yaw Owusu-Manu**

IT Support & Cybersecurity Professional

CompTIA Security+ Certified

GitHub: https://github.com/YawOManu

---

## 📌 Project Status

**Development Stage: Functional Prototype**

GeoLocator is an evolving Python application.

Current development focuses on improving usability,
location processing, and the graphical interface.

---

## 📄 License

No license has been selected yet.

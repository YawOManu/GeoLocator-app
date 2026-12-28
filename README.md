# 🌍 GeoLocator

### Multi-Location Geographic Midpoint Finder

**Developed by Yaw Owusu-Manu**

GeoLocator is a Python desktop application designed to help users find an approximate common geographic point between multiple locations.

Users can enter two or more addresses, retrieve geographic coordinates, and calculate a central point based on their entered locations.

The application features a retro-inspired black-and-neon-green graphical interface.

---

## 🚀 Features

- 🖥️ Interactive desktop GUI built with Tkinter
- 📍 Multiple address input fields
- ➕ Add additional locations dynamically
- ➖ Remove individual locations
- 📜 Scrollable location list
- 🌍 Address-to-coordinate conversion
- 🧭 Latitude and longitude display
- 🎯 Approximate geographic midpoint calculation
- 🔄 Animated neon-green loading indicator
- ⚡ Background processing during location searches
- 🧹 Clear All functionality
- ⚠️ Error handling for unsuccessful searches

---

## 📸 Application Screenshots

### 1. Main Application Interface

GeoLocator features a black-and-neon-green desktop interface with multiple address fields, a scrollable location list, and controls for managing locations.
## 🎬 GeoLocator Demo

Watch GeoLocator progress from its ready state through location scanning to completed coordinate results.

![GeoLocator Demo](GeoDemo created from application screenshots.*
![GeoLocator Main Interface](Screenshot%202026-12-27%20205629.png)

### 2. Location Scanning

An animated neon-green loading indicator provides visual feedback while GeoLocator processes location searches.

![GeoLocator Loading Animation](Screenshot%202026-12-27%20205818.png)

### 3. Completed Location Search

GeoLocator displays resolved addresses and geographic coordinates.

This example demonstrates searches for:

- Norfolk, Virginia
- Bronx, New York
- Columbus, Ohio

![GeoLocator Completed Search](Screenshot%202026-12-27%20210615.png)

### 4. Geographic Midpoint Results

GeoLocator calculates an approximate common geographic point using valid location coordinates.

**Example results:**

- Latitude: 39.219427
- Longitude: -77.723085
- Valid locations: 3

![GeoLocator Geographic Midpoint](Screenshot%202026-12-27%20210256.png)

**Important:** The geographic midpoint is an arithmetic average of coordinates. It does not account for driving distances, public transportation, accessibility, or geographic obstacles

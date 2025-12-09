# Smart Transport System

Smart Transport System is a Django-based web application that helps everyday travelers manage and analyze their frequent routes. It combines routes, maps, distance, estimated time, weather information, personal notes, and (where available) live traffic insights in a single dashboard.

## Features

- **Route Management**
  - Create named routes (e.g. *Home → Work*, *School*, *Airport*).
  - Store start point, end point, distance, and estimated travel time.
  - Edit and delete routes.
  - Mark important routes as **favorites** for quick access.

- **Route Details**
  - View clear route information (origin, destination, distance).
  - Interactive **Leaflet map** showing the route path.
  - **Weather information** for the start location.
  - Simple **route suggestions/advice** based on weather and distance.
  - Attach **notes** to routes (e.g. “avoid this road during rain”, “leave 10 minutes earlier on Mondays”).

- **Traffic Integration**
  - Uses the **TomTom API** to request live routing and traffic incidents.
  - When traffic data is available, shows travel time with traffic and relevant incidents.
  - When the API cannot calculate a route (e.g. coverage or map-matching issues), the app handles it gracefully and shows:
    > “Live traffic is not available for this route. Distance and duration are still shown.”

- **Dashboard**
  - Landing page with:
    - Recent routes
    - Important notes
    - Current weather for a default location
    - Daily quote and travel tip

## Tech Stack

- **Backend:** Django 6.x, Python 3.14
- **Frontend:** HTML, Bootstrap, JavaScript
- **Mapping:** Leaflet.js + TomTom Maps SDK
- **APIs:**  
  - Custom routing & weather service wrappers  
  - TomTom routing/traffic APIs  
- **Database:** SQLite (development)

## Getting Started

### Prerequisites

- Python 3.14+
- pip / venv
- A TomTom API key (for traffic features)
- A weather API key (configured in environment/settings)

### Installation

```bash
git clone [https://github.com/GiftMwashigadi/Smart-Transport-System.git](https://github.com/GiftMwashigadi/Smart-Transport-System.git)
cd Smart-Transport-System

python -m venv venv
source venv/Scripts/activate  # Windows (Git Bash / PowerShell)

pip install -r requirements.txt

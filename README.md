# Operating Theatre Dashboard

A web-based dashboard for monitoring operating theatre complex operations, built with Plotly Dash.

## Features

- **Overview Statistics**: Real-time display of total cases, on-time start rate, average delay, and occupancy status
- **Theatre Cards**: Individual cards for each of 8 theatres showing surgery type, current/next cases, staff assignments, and case progress
- **Scrolling Alerts**: Continuous horizontal scrolling notifications for important updates

## Requirements

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Dash server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:8050
```

The application will run on `0.0.0.0:8050` by default, making it accessible from other devices on your network.

## Deployment

### Local Network Deployment
The application is configured to run on `0.0.0.0:8050`, making it accessible from any device on your local network. Simply run `python app.py` and access it via `http://<your-ip-address>:8050`.

### Production Deployment
For production deployment, consider using:

- **Gunicorn** (recommended for production):
```bash
pip install gunicorn
gunicorn app:server --bind 0.0.0.0:8050
```

- **Docker**: Create a Dockerfile and deploy as a container
- **Cloud platforms**: Deploy to Heroku, AWS, Azure, or similar platforms

## Configuration

All data is currently hardcoded in `app.py`. To connect to a database or API:

1. Modify the data dictionaries (`overview_data`, `theatres`, `alerts`) in `app.py`
2. Replace hardcoded values with database queries or API calls
3. Add update intervals using Dash's `dcc.Interval` component for real-time updates

## Project Structure

```
dashboard/
├── app.py              # Main Dash application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Technologies Used

- **Dash**: Web framework for building analytical web applications
- **Plotly**: Interactive graphing library
- **Dash Bootstrap Components**: Bootstrap-styled components for Dash
- **Pandas**: Data manipulation (for future database integration)

## License

This project is provided as-is for operating theatre management purposes.


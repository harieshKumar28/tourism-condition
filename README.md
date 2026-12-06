# CrowdCast – Tourism Intelligence Platform

CrowdCast is a machine learning-based tourism intelligence project designed to help travellers explore popular Indian destinations using historical weather analysis.

The platform analyses historical weather patterns and classifies destinations into different weather categories to help travellers make more informed travel decisions.

 Features

- **Multi-Destination Analysis:** Explore Ooty, Kodaikanal, Munnar, Goa and Jaipur.
- **Historical Weather Analysis:** Uses weather data from 2015 to 2025.
- **Weather Classification:** Groups weather patterns into Cool, Rainy and Hot and Dry categories using K-Means clustering.
- **Monthly Analysis:** Examine historical weather conditions for each month.
- **Interactive Web Interface:** Select a destination and month to view the analysis.
- **REST API:** Flask backend connects the frontend with the trained machine learning model.

 Destinations Supported

- Ooty
- Kodaikanal
- Munnar
- Goa
- Jaipur

 Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Machine Learning | Scikit-learn, K-Means |
| Data Processing | Pandas, NumPy |
| Data Visualization / Analysis | Matplotlib |
| Data Storage | CSV |
| Weather Data Source | Open-Meteo Historical Weather API |

 Machine Learning Approach

CrowdCast currently uses the K-Means clustering algorithm to identify historical weather patterns.

 Input Features

- Average Temperature
- Maximum Temperature
- Minimum Temperature
- Total Rainfall
- Rainy Days

 Weather Categories

- Cool
- Rainy
- Hot and Dry

The input features are standardized using StandardScaler before clustering.

**Note:** The current machine learning model performs weather-pattern classification, not actual tourist crowd prediction. Low, Moderate and High crowd prediction is a planned future enhancement requiring suitable historical visitor-count data.

Project Structure

```text
CrowdCast/
│
├── app.py
├── train_model.py
├── predict_weather.py
├── predict_destination.py
├── collect_weather.py
├── monthly_weather.py
├── calendar_features.py
├── prepare_datasets.py
├── analyze_tourism.py
│
├── weather_model.pkl
├── weather_scaler.pkl
│
├── dataset/
│   ├── raw/
│   └── processed/
│       ├── weather_daily.csv
│       ├── monthly_weather.csv
│       ├── crowdcast_features.csv
│       └── weather_clusters.csv
│
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

 Installation and Setup

 1. Clone the Repository

```bash
git clone https://github.com/harieshKumar28/tourism-condition.git
cd tourism-condition
```

 2. Install Dependencies

```bash
pip install flask flask-cors pandas numpy scikit-learn joblib
```

 3. Run the Flask Backend

```bash
python app.py
```

The backend will run at:

```text
http://127.0.0.1:5000
```

 4. Open the Frontend

Open `frontend/index.html` in your web browser.

Make sure the Flask backend is running before using the application.

Future Enhancements

- Actual tourist crowd prediction using historical visitor statistics.
- Low, Moderate and High crowd classification.
- Monthly tourist footfall analysis.
- Weather-based travel recommendations.
- Identification of less-crowded alternative destinations.
- Interactive tourism analytics dashboard.

 Project Objective

The objective of CrowdCast is to explore how machine learning and historical tourism and weather data can support smarter travel planning.

Author

**Hariesh Kumar**

GitHub: [@harieshKumar28](https://github.com/harieshKumar28)


AQU-03: Turbidity versus Dissolved Oxygen

PROJECT DESCRIPTION

AQU-03 is a research data analytics web application developed using Python and Flask. It examines the statistical association between water turbidity and dissolved oxygen readings in freshwater aquaculture ponds.

The system processes real sensor datasets, performs statistical analyses, and presents the results through tables, graphs, and interactive animations.


RESEARCH OBJECTIVES

1. Examine the association between turbidity and dissolved oxygen.
2. Generate descriptive statistical summaries.
3. Perform Pearson and Spearman correlation analyses.
4. Identify potential outliers using the IQR method.
5. Compare measurement distributions across ponds.
6. Present findings through data visualizations and animations.


DATASET

Dataset: Sensor-Based Aquaponics Fish Pond Datasets

Source: Udanor et al. (2022)

Number of available ponds: 11
Total processed observations: 1,013,270
Collection period: June to mid-October 2021
Recording interval: Approximately every five seconds


TECHNOLOGIES USED

Python
Flask
Flask-Login
Flask-WTF
Flask-SQLAlchemy
SQLite
Pandas
NumPy
SciPy
Matplotlib
Plotly
HTML
CSS
JavaScript


STATISTICAL METHODS

Descriptive Statistics
Pearson Correlation
Spearman Rank Correlation
Interquartile Range (IQR)
Kruskal-Wallis H-test


MAIN FEATURES

User registration and authentication
Password hashing
Protected dashboard
Research analysis page
Statistical results tables
Static data visualizations
Interactive data animations
Research methodology page


PROJECT STRUCTURE

AQU_03_Madrona/
│
├── analysis/
├── data/
├── outputs/
│   ├── static/
│   ├── animations/
│   └── tables/
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── animations/
├── templates/
├── app.py
├── models.py
├── forms.py
├── requirements.txt
├── README.md
└── .gitignore


HOW TO RUN THE APPLICATION

1. Clone or download the repository.
2. Create and activate a Python virtual environment.
3. Install the required packages using:

pip install -r requirements.txt

4. Set the Flask secret key using an environment variable.

PowerShell:

$env:SECRET_KEY = "your-secret-key"

5. Run the application:

python app.py

6. Open your browser and visit:

http://127.0.0.1:5000/


RESEARCH LIMITATIONS

Correlation does not establish causation.
Repeated sensor readings may exhibit temporal dependence.
The dissolved oxygen measurement unit requires further verification.
Sensor limitations and differences in pond conditions may affect the results.


DATA SOURCE

Udanor et al. (2022). Sensor-Based Aquaponics Fish Pond Datasets.

https://pmc.ncbi.nlm.nih.gov/articles/PMC9253161/

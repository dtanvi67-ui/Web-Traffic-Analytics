# Web Traffic Analytics

A beginner-friendly Python project to analyze website traffic, understand visitor behaviour, measure engagement, and identify where users leave a website.

## Project objectives
- Measure page views, unique visitors, sessions, and average session duration.
- Compare traffic sources and devices.
- Identify high-exit pages and common drop-off points.
- Explore user journeys from landing page to later pages.
- Present findings in an interactive Streamlit dashboard.

## Dataset
`data/web_traffic.csv` is a **synthetic practice dataset** created for this portfolio project. It contains event-level records with session ID, user ID, timestamp, page, event type, time spent, traffic source, device, and conversion status. It is not real Google Analytics data.

## Tech stack
- Python
- Pandas
- Matplotlib
- Streamlit

## Project structure
```
Web-Traffic-Analytics/
├── app.py
├── analysis.py
├── requirements.txt
├── data/
│   └── web_traffic.csv
└── README.md
```

## Run locally
1. Clone or download this repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the dashboard:
   ```bash
   streamlit run app.py
   ```
4. To run the command-line analysis:
   ```bash
   python analysis.py
   ```

## Key metrics
- **Page views:** total page-view events.
- **Unique visitors:** distinct users.
- **Sessions:** distinct browsing sessions.
- **Average session duration:** total recorded time per session, averaged across sessions.
- **Bounce sessions:** sessions with only one recorded page.
- **Exit page:** the final page recorded in each session.
- **Conversion rate:** percentage of sessions marked as converted.

## Analysis questions
1. Which pages receive the most views?
2. Which traffic sources bring the most sessions?
3. Which devices are most frequently used?
4. Which pages are common final pages in a session?
5. How do visitors move through pages?
6. Which sessions result in a conversion?

## Important note
This project uses sample data to demonstrate an analytics workflow. Replace the CSV with an appropriately anonymized export from your own analytics platform before drawing conclusions about a real website.

## Tutorial reference
[Google Analytics 4 tutorial for beginners (2026 update)](https://youtu.be/-Y-RQtYLpHM)

## Author
Portfolio project by **Tanvi Yogesh Deshmukh**.

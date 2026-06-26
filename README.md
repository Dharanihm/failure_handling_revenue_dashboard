# Failure Handling & Resilience Revenue Dashboard


## Project Overview

A revenue analytics dashboard built using Flask to analyze deeper revenue metrics.

The project provides:

- Total Revenue tracking
- User revenue analysis
- ARPU calculation
- Cohort revenue analysis
- Error handling for missing data


## Features

### ARPU

Average Revenue Per User:

ARPU = Total Revenue / Total Users


### Cohort Revenue

Groups customers based on acquisition month
and analyzes revenue contribution.


## Tech Stack

- Python
- Flask
- Pandas
- Chart.js
- HTML/CSS


## Project Structure


failure_handling_revenue_dashboard/

app.py

data/

templates/

static/


## Run Locally


Install dependencies:

pip install -r requirements.txt


Run:

python app.py


Open:

http://localhost:5000



## Deployment

Deployed using Render.

Start Command:


gunicorn app:app

 
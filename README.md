# EventIQ — Event Attendance & Venue Intelligence

EventIQ is a smart web application that helps event organizers **predict attendance**, **evaluate venues**, and **make data-driven decisions** before finalizing event logistics.

---

##  Overview

Planning an event involves uncertainty — especially around **how many people will attend** and **which venue fits best**.

EventIQ solves this by:
- Predicting attendance ranges
- Recommending suitable venues
- Providing confidence levels
- Offering simple explanations for decisions

---

## Core Functionality
- Event form input
- Attendance prediction (Low / Expected / High)
- Venue or area ranking
- Suitability score per venue
- Top 3 venue recommendations
- Simple explanations for recommendations

## Inputs

The system takes the following event details:

- Event type
- Public or private event
- Invitee count
- City
- Date and time
- Free or paid event
- Indoor or outdoor
- Budget range


## Outputs

After submission, EventIQ provides:

- Predicted attendance range
- Confidence level (Low / Medium / High)
- Best-matching venues
- Suitability score for each venue
- Warnings and planning tips

---

## Installation & Setup

### 1. Clone the Repository
git clone https://github.com/lakshmisriboppana/eventiq.git

cd eventiq
### 2. Install Dependencies
pip install -r requirements.txt
### 3. Initialize Database
sqlite3 database/eventiq.db < database/schema.sql
### 4. Run the Application
python app.py

---
## Tech Stack
Backend: Flask (Python)

Frontend: HTML, CSS, JavaScript

Database: SQLite

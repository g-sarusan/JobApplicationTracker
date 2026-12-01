# Job Application Tracker 

A Python, PostgreSQL, and Streamlit application for tracking job applications, managing application statuses, and analyzing job search performance through an interactive dashboard. 

## Overview 

Managing multiple job applications across different companies, roles, and job boards can become difficult without a centralized tracking system.

This project addresses that problem by providing a structured database and interactive dashboard to organize application records, track progress through recruitment stages, and analyze job search activity.

The project also serves as a practical demonstration of Python development, SQL database management, data processing, and business intelligence.

## Technologies Used 

Python – Application logic, data processing, and database interactions 

PostgreSQL – Relational database for storing applications and status history 

SQL – Data manipulation, querying, aggregation, and analysis 

Pandas – Data cleaning, transformation, and analytical processing 

Streamlit – Interactive dashboard and user interface 

Psycopg – Python-to-PostgreSQL connectivity 

python-dotenv – Environment variable and database credential management 

Git & GitHub – Version control and project management 


## Project Structure
JobApplicationTracker/
│
├── main.py             # Main application entry point
├── database.py         # Database connection management
├── applications.py    # Application and status management
├── analytics.py        # Data analysis and calculations
├── dashboard.py        # Streamlit dashboard
├── test_status.py      # Status management tests
│
├── requirements.txt    # Python dependencies
├── .gitignore          # Files excluded from version control
├── .env                # Local database credentials (not committed)
└── README.md           # Project documentation

## Database Design
The application uses PostgreSQL with two primary tables.

## Applications

Stores individual job application records.

Key fields include:

application_id: Unique application identifier

company: Company name

role: Position applied for

resume_name: Resume version used

resume_family: Resume category

source: Application source

applied_at: Application submission date

current_status: Current recruitment stage

url: Job posting URL


## Status History

Maintains a record of application status changes.

Key fields include:

event_id: Unique status event identifier

application_id: Reference to the associated application

status: Recruitment status

updated_at: Timestamp of the status change

notes: Additional information about the status update

The relationship between these tables allows the application to maintain a history of recruitment progress rather than only storing the latest status.

## Current Features

Store and manage job application records in PostgreSQL.

Prevent duplicate applications using a unique job URL constraint.

Track recruitment stages, including Applied, Assessment, Interview, Final Round, Offer, Rejected, Withdrawn, and Ghosted.

Record status changes and associated notes in a separate history table.

Analyze application activity by resume category.

Calculate application and interview metrics.

Visualize application trends across different time periods.

Display application records through a Streamlit dashboard.


## Setup and Installation

## 1. Clone the Repository

git clone https://github.com/g-sarusan/JobApplicationTracker.git
cd JobApplicationTracker

## 2. Create a Virtual Environment

python -m venv .venv

Activate the environment:

Windows PowerShell:

.venv\Scripts\Activate.ps1

## 3. Install Dependencies

pip install -r requirements.txt

## 4. Configure Environment Variables

Create a .env file in the project root directory.

Add your PostgreSQL connection details:

DB_HOST=localhost
DB_PORT=5432
DB_NAME=job_tracker
DB_USER=your_username
DB_PASSWORD=your_password

Replace the example values with your local PostgreSQL configuration.

## 5. Set Up PostgreSQL

Create a PostgreSQL database named job_tracker.

Create the required applications and status_history tables using the database schema defined in the project.

## 6. Run the Application

Launch the Streamlit dashboard:

streamlit run dashboard.py

## Potential Future Improvements

Add interactive filtering by company, application status, and resume category.

Implement additional recruitment conversion metrics.

Develop more detailed analytics using status history.

Add automated application data imports.

Introduce data validation and expanded automated testing.

Deploy the dashboard to a cloud hosting platform.


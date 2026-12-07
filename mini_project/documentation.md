# Mini Project Report

# Vehicle Fleet Maintenance Advisor

## 1. Title of the Project

**Vehicle Fleet Maintenance Advisor – An AI-Powered Fleet Monitoring and Predictive Maintenance Support System**

**Technology Stack:** Python, Streamlit, Pandas, Groq API and CSV.

## 2. Problem Statement

Managing a fleet of vehicles requires continuous monitoring of service history, odometer readings, maintenance costs and upcoming service requirements.

In traditional fleet management, maintenance schedules are often tracked manually using spreadsheets or service records. This can lead to missed service intervals, delayed maintenance, incorrect records and difficulty analysing maintenance expenses.

The objective of this project is to develop an AI-powered Vehicle Fleet Maintenance Advisor that helps fleet managers monitor vehicle service records, identify vehicles due for maintenance, analyse maintenance costs and generate weekly maintenance schedules.

The system uses predefined maintenance rules to identify vehicles requiring service and Generative AI to provide maintenance explanations and scheduling recommendations.

**Key Problems Addressed:**

- Difficulty tracking service history for multiple vehicles.
- Missing or delayed maintenance schedules.
- Manual calculation of distance travelled since the last service.
- Difficulty identifying vehicles overdue for maintenance.
- Lack of clear maintenance cost analysis.
- Time-consuming preparation of weekly maintenance schedules.

## 3. Working Flow and Technologies Used

### 3.1 Overall Working Flow

The application follows this workflow:

1. **CSV Upload:** The fleet manager uploads a CSV file containing vehicle service records.
2. **Data Validation:** Python and Pandas validate the uploaded dataset and check for missing columns, empty files and invalid values.
3. **Data Processing:** Pandas calculates the distance travelled since the last service and the number of days since the previous service.
4. **Maintenance Detection:** The system identifies vehicles due for maintenance using the predefined distance and time conditions.
5. **Cost Analysis:** Pandas calculates maintenance costs and groups them by vehicle type.
6. **AI Processing:** The verified maintenance records and cost summaries are sent to the Groq API for AI-generated explanations and insights.
7. **Schedule Generation:** AI generates a structured weekly maintenance schedule in JSON format.
8. **Validation:** Python verifies that the vehicle IDs in the generated schedule exactly match the vehicles identified as due.
9. **Output:** The application displays maintenance results, cost analysis, AI notes and allows the schedule to be downloaded.

### 3.2 Technologies and Why They Are Used

**1. Python – Main Programming Language**

Python is used to develop the application and implement the backend logic.

Why Python?

- Simple and beginner-friendly syntax.
- Supports data processing and AI integration.
- Provides libraries for building interactive applications.
- Makes it easier to implement maintenance rules and validation.

**2. Streamlit – Frontend and Application Interface**

Streamlit is used to create the web application interface using Python.

Why Streamlit instead of HTML, CSS and JavaScript?

- Allows us to create a web interface without developing a separate frontend.
- Provides built-in components such as file uploaders, tables, charts and buttons.
- Integrates directly with Python backend code.
- Makes application development faster.
- Supports deployment through Streamlit Community Cloud.

The application interface and backend logic are managed through `app.py`.

**3. Pandas – Backend Data Processing**

Pandas is used to read, process, validate and analyse the CSV dataset.

Why Pandas?

- Reads CSV files into DataFrames.
- Handles missing values and invalid records.
- Performs calculations on odometer readings and service dates.
- Filters vehicles based on maintenance conditions.
- Calculates totals and cost summaries.
- Groups maintenance expenses by vehicle type.

All numerical calculations and maintenance decisions are performed using Pandas, not AI.

**4. Groq API – Generative AI Integration**

Groq API is used to connect the application to a Large Language Model.

Why use an API?

- Allows the application to communicate with an external AI model.
- Generates natural-language maintenance explanations.
- Produces cost trend summaries.
- Helps generate structured weekly maintenance schedules.
- Avoids building and hosting a separate AI model.

**Model Used:** `openai/gpt-oss-20b`

The model is accessed through the Groq Python library.

The API key is stored securely in `.streamlit/secrets.toml` locally and in Streamlit Cloud Secrets after deployment. It is never hardcoded in the application.

**5. CSV – Dataset Storage**

CSV is used to store vehicle service records.

Why CSV?

- Easy to create and edit.
- Supported by Pandas.
- Suitable for structured tabular data.
- Easy for fleet managers to upload.

**6. GitHub – Version Control and Code Storage**

GitHub is used to store the project source code, track changes and maintain project files.

**7. Streamlit Community Cloud – Deployment**

Streamlit Community Cloud is used to host the application online and provide a public website link.

### 3.3 Maintenance Detection Logic

The application follows two predefined maintenance conditions.

**Distance-Based Maintenance:**

A vehicle becomes due when the distance travelled since its previous service is greater than or equal to 10,000 km.

Formula:

Distance Travelled = Current Odometer − Previous Service Odometer

**Time-Based Maintenance:**

A vehicle becomes due when 180 days or more have passed since its previous service.

**Final Decision Rule:**

A vehicle is classified as due if either the distance condition OR the time condition is satisfied.

The system also identifies:

- Missing service history.
- Missing odometer readings.
- Current odometer readings lower than previous service readings.

These records are flagged as data quality issues rather than being treated as normal maintenance records.

### 3.4 AI Prompts and Their Purpose

The following are the planned prompts for the three AI features.

**Prompt 1 – AI Maintenance Notes**

Purpose: Explain why an identified vehicle requires maintenance.

Prompt:

"You are a vehicle fleet maintenance advisor. Analyse the supplied vehicle service information and explain why the vehicle is due for maintenance. Use only the supplied data and verified maintenance conditions. Clearly mention whether the vehicle is due because of the distance limit or the 180-day service interval. Do not diagnose mechanical faults or invent information. Return a concise maintenance note."

**Prompt 2 – AI Cost Trend Analysis**

Purpose: Generate understandable insights from maintenance cost summaries.

Prompt:

"You are a fleet maintenance cost analyst. Analyse the supplied maintenance cost summary grouped by vehicle type. Explain the cost trends, identify which vehicle category has the highest maintenance expenditure and provide a concise summary for fleet managers. Use only the supplied figures. Do not calculate or invent totals. Return a structured summary."

**Prompt 3 – Weekly Maintenance Schedule**

Purpose: Generate a structured maintenance schedule for vehicles already identified as due.

Prompt:

"You are a fleet maintenance scheduling assistant. Generate a weekly maintenance schedule using only the supplied verified due vehicles. Organise the vehicles into a seven-day schedule and return valid JSON containing the vehicle ID, vehicle type, scheduled day and maintenance reason. Do not invent, add or remove vehicle IDs. Every due vehicle must appear exactly once. Do not diagnose mechanical problems."

**Important AI Rule:**

AI is not responsible for deciding whether a vehicle is due. Python and Pandas make the maintenance decision. AI only generates explanations, insights and scheduling recommendations using verified data. Python validates the generated schedule against the original due list.

## 4. Input and Dataset

### 4.1 Input

The application accepts a CSV file containing vehicle service records.

The dataset used in this project is synthetically generated for demonstration and testing purposes.

**Dataset File Name:** `fleet_service.csv`

**Number of Records:** 120 vehicle records.

**File Format:** CSV.

### 4.2 Dataset Attributes

| Column Name | Description |
| --- | --- |
| vehicle_id | Unique vehicle identification number |
| vehicle_type | Vehicle category – Bus, Van or Car |
| service_date | Date of the previous service |
| odometer_km | Odometer reading at the previous service |
| current_km | Current odometer reading |
| service_type | Previous service type – Oil change, Brake, Tyre or General |
| cost | Previous service cost in INR |

### 4.3 Dataset Edge Cases

Two special records were included to test data quality handling.

- **VEH119:** Missing service date and odometer readings. The system identifies insufficient service history.
- **VEH120:** Current odometer reading is lower than the previous service odometer. The system flags this as a data error.

These records help verify that the application does not make incorrect maintenance decisions based on incomplete or invalid data.

## 5. Screenshots of the Output

![image.png](image.png)

![image.png](image%201.png)

![image.png](image%202.png)

![image.png](image%203.png)

![image.png](image%204.png)

![image.png](image%205.png)

## 6. Future Enhancements

The following features can improve the application in future versions:

1. **Real-Time Vehicle Tracking:** Integrate GPS systems to monitor vehicle locations and odometer readings.
2. **Database Integration:** Use MongoDB or MySQL to store and manage larger vehicle service histories.
3. **Automated Notifications:** Send email or SMS alerts to fleet managers when vehicles become due for maintenance.
4. **Advanced Predictive Maintenance:** Use historical maintenance data and machine learning techniques to estimate future maintenance requirements.
5. **Maintenance History Dashboard:** Provide detailed service history and cost reports for individual vehicles.
6. **Interactive Scheduling:** Allow fleet managers to modify and approve AI-generated weekly schedules.
7. **Role-Based Access:** Introduce separate accounts and permissions for administrators, fleet managers and maintenance staff.
8. **Advanced Analytics:** Add monthly and yearly maintenance expenditure reports and vehicle performance comparisons.

## 7. Final Conclusion

The Vehicle Fleet Maintenance Advisor demonstrates how Python, data processing and Generative AI can be combined to simplify fleet maintenance management.

The application uses Streamlit to provide an interactive web interface and Pandas to process vehicle service records, identify maintenance requirements and analyse costs.

The Groq API provides the Generative AI capability required to produce understandable maintenance explanations, cost insights and weekly maintenance schedules.

A key feature of the system is the separation of rule-based maintenance decisions from AI-generated recommendations. This helps maintain reliable results by ensuring that AI cannot independently add or remove vehicles from the verified maintenance list.

The project provides a foundation for more efficient vehicle fleet management by reducing manual work, improving data visibility and supporting better maintenance planning.

**Overall, the project demonstrates the practical application of Generative AI and data analytics in solving a real-world fleet maintenance problem.**

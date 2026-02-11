# 📊 Monday.com BI Chat Agent

An AI-powered Business Intelligence Chat Agent that connects to Monday.com boards and generates real-time executive insights.

Built using:

* FastAPI (Backend API)
* Streamlit (Chat Interface)
* Pandas (Data processing)
* Koyeb (Deployment)



## 🚀 Live Demo

Replace this with your deployed URL:
[https://your-koyeb-url.koyeb.app](https://your-koyeb-url.koyeb.app)



## 🎯 Objective

This application acts as a BI Assistant for leadership teams.

It fetches data from:

* Deals Board
* Work Orders Board

And generates:

* Pipeline summaries
* Forecast analysis
* Sector breakdowns
* Risk insights
* Operational red flags

Users can ask business questions via a chat interface.

---

## 🏗 Architecture

Monday.com API
↓
Data Fetch Layer
↓
Data Cleaning (Pandas)
↓
Metrics Engine
↓
FastAPI Backend
↓
Streamlit Chat Interface
↓
User


## 📌 Features

1. Leadership Update

* Total Open Deals
* Total Pipeline Value
* Weighted Forecast
* Stage Distribution
* Risk Insights

2. Operational Risk Detection

* High receivables
* Billing issues
* Not started projects

3. Interactive Chat Interface

* Ask natural language business questions
* Get formatted executive summaries
* Clean UI with Streamlit



## 🛠 Tech Stack

Backend API: FastAPI
Frontend: Streamlit
Data Processing: Pandas
Deployment: Koyeb
API Integration: Monday.com GraphQL



## 📂 Project Structure

monday-bi-agent/
│
├── app/
│   ├── main.py
│   ├── monday_client.py
│   ├── data_cleaning.py
│   ├── metrics.py
│   └── insights.py
│
├── streamlit_app.py
├── requirements.txt
└── README.md


## ⚙️ Local Setup Instructions

1. Clone the repository

   git clone [https://github.com/your-username/monday-bi-agent.git](https://github.com/your-username/monday-bi-agent.git)
   cd monday-bi-agent

2. Install dependencies

   pip install -r requirements.txt

3. Create a .env file in the root directory and add:

   MONDAY_API_KEY=your_api_key_here
   DEALS_BOARD_ID=xxxx
   WORK_BOARD_ID=xxxx

4. Run Streamlit

   streamlit run streamlit_app.py



## 🌐 Deployment (Koyeb)

Run command used in Koyeb:

streamlit run streamlit_app.py --server.port $PORT --server.address 0.0.0.0



## 📊 Sample Output

Current Quarter Pipeline Overview:

• Open Deals: 41
• Total Pipeline Value: ₹377,074,708.64
• Weighted Forecast: ₹231,059,393.55

Top Performing Sector: Tender

Risk Insight:
High number of deals stuck in proposal stage.



## 🔐 Environment Variables

MONDAY_API_KEY – Monday.com API Key
DEALS_BOARD_ID – Deals Board ID
WORK_BOARD_ID – Work Orders Board ID


## 📈 Business Impact

* Real-time pipeline visibility
* Faster executive reporting
* Early risk detection
* Improved revenue forecasting


## 🧠 Future Improvements

* Natural language query classification
* Vector database for contextual memory
* Advanced forecasting models
* Role-based dashboards



Monday.com Business Intelligence Agent

Overview

This project implements a Founder-Level Business Intelligence Agent that integrates with monday.com boards (Deals and Work Orders) to generate real-time executive insights.

The system transforms messy operational data into structured business intelligence via a conversational API.

Architecture

FastAPI backend

Monday.com GraphQL API integration

Data normalization layer (Pandas)

Analytics engine

Risk detection engine

Conversational routing layer

Cloud deployable (Render)

Core Features

Pipeline forecasting (current quarter)

Weighted revenue modeling

Sector-level breakdown

Funnel stage analysis

Operational risk detection

Leadership update generation

Conversational /ask endpoint

Data Resilience Strategy

Revenue strings normalized to numeric

Date coercion with error handling

Probability mapped to weighted numeric values

NaN handling for JSON compliance

Missing data gracefully excluded

Endpoints

/pipeline

/operational-risk

/leadership-update

/ask

/docs
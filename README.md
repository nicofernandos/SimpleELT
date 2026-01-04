# Simple ELT Pipeline with PostgreSQL, Docker, and CI/CD

## 📌 Overview

This repository contains a **simple but production-oriented ELT (Extract, Load, Transform) pipeline**
designed to demonstrate **core Data Engineering practices**.

The pipeline processes an **online retail transaction dataset**, loads raw data into PostgreSQL,
applies SQL-based transformations, and produces analytics-ready tables.

This project is intentionally scoped to be:

- Easy to understand
- Reproducible on any machine
- Aligned with industry best practices

---

## 🎯 Project Goals

- Demonstrate ELT pipeline design
- Apply SQL-based transformations
- Automate pipeline execution using Python
- Containerize the pipeline using Docker
- Validate the project using CI with GitHub Actions
- Follow clean Git and CI/CD workflows

## 🏗️ High-Level Architecture

#### CSV Dataset

#### ↓

#### PostgreSQL (raw schema)

#### ↓

#### SQL Transformations

#### ↓

#### PostgreSQL (analytics schema)

#### ↓

#### Python Automation

#### ↓

#### Docker Container

#### ↓

#### GitHub Actions CI

## 🧰 Tech Stack

| Category               | Technology         |
| ---------------------- | ------------------ |
| Language               | Python 3.10        |
| Database               | PostgreSQL         |
| Data Processing        | SQL (ELT approach) |
| Containerization       | Docker             |
| CI/CD                  | GitHub Actions     |
| Environment Management | python-dotenv      |

## 📂 Repository Structure

├── scripts/
│ └── run_pipeline.py # Main pipeline execution script
├── sql/
│ └── transform_sales.sql # SQL transformation logic
├── .github/
│ └── workflows/
│ └── ci.yml # CI pipeline definition
├── Dockerfile
├── requirements.txt
├── .gitignore
└── README.md

---

## 🔄 ELT Workflow Explanation

### 1️⃣ Extract

- Source data is an **online retail CSV dataset**
- The dataset is **not included** in this repository
- This follows best practices (raw data should not be committed to Git)

### 2️⃣ Load

- Raw data is loaded into PostgreSQL under the `raw` schema
- No transformations are applied at this stage

### 3️⃣ Transform

- SQL transformations create analytics-ready tables under the `analytics` schema
- Includes:
  - Filtering invalid records
  - Revenue calculation
  - Timestamp normalization

---

## ⚙️ Prerequisites

To run this project locally, you need:

- Python 3.10+
- PostgreSQL (running locally or via Docker)
- Docker & Docker Desktop
- Git

---

## 🛠️ Local Setup (Step-by-Step)

### 1️⃣ Clone Repository

```bash
git clone https://github.com/<your-username>/SimpleELT.git
cd SimpleELT
```

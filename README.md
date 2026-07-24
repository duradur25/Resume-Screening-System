# Resume Screening System API

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116-green)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-success)
![Beanie](https://img.shields.io/badge/ODM-Beanie-orange)

A RESTful Resume Screening System built with **FastAPI**, **MongoDB Atlas**, and **Beanie ODM**. This project enables recruiters to manage candidates, create job postings, and automatically evaluate job applications by matching candidate skills against job requirements.

## 🚀 Features

### Candidate Management
- Register new candidates
- Retrieve candidate information

### Job Management
- Create job postings
- Retrieve available jobs

### Application Management
- Submit job applications
- Retrieve submitted applications

### Resume Screening
- Automatic skill matching
- Resume score calculation
- Minimum skill validation before application submission

---

## 🛠 Tech Stack

- Python 3.11+
- FastAPI
- MongoDB Atlas
- Beanie ODM
- Pydantic
- PyMongo
- Uvicorn
- python-dotenv

---

## 📂 Project Structure

```text
Resume-Screening-System/
│
├── app/
│   ├── databases/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙ Installation

Clone the repository

```bash
git clone https://github.com/duradur25/Resume-Screening-System.git
```

Move into the project directory

```bash
cd Resume-Screening-System
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install project dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
DB_URL=your_mongodb_atlas_connection_string
```

Example:

```env
DB_URL=mongodb+srv://username:password@cluster.mongodb.net/
```

---

## ▶ Running the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Interactive API Documentation (Swagger)

```
http://127.0.0.1:8000/docs
```

Alternative Documentation (ReDoc)

```
http://127.0.0.1:8000/redoc
```

---

## 📌 API Endpoints

### Candidates

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/candidates/` | Register a new candidate |
| GET | `/candidates/` | Get all candidates |

### Jobs

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/jobs/` | Create a new job |
| GET | `/jobs/` | Get all jobs |

### Applications

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/applications/` | Submit a job application |
| GET | `/applications/` | Get all submitted applications |

---

## 📈 Resume Matching Workflow

```text
Candidate Skills
        │
        ▼
Extract Matching Skills
        │
        ▼
Calculate Resume Score
        │
        ▼
Validate Minimum Required Skills
        │
        ▼
Create Job Application
```

---

## 📚 Learning Objectives

This project demonstrates:

- REST API development using FastAPI
- Backend architecture with Router-Service pattern
- MongoDB integration using Beanie ODM
- NoSQL data modeling
- Resume screening business logic
- API documentation with Swagger UI

---

## 👨‍💻 Author

**Duta Rahmatullah**

GitHub: https://github.com/duradur25

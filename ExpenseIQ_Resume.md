# ExpenseIQ - Resume Project Summary

Here is a curated summary of your project, structured specifically for your resume. You can copy the sections that best fit your resume's format.

## Resume Header / Short Summary
**ExpenseIQ - Full-Stack Personal Finance Manager** | *April 2026 – August 2026*
*Technologies: Python, Dart, Flutter, Django, Django REST Framework, PostgreSQL, Riverpod, JWT, Railway*

---

## Action-Oriented Bullet Points
*Tip: Choose 3 to 5 bullet points that best align with the job you are applying for.*

- **End-to-End Development:** Engineered a multiuser, cross-platform mobile application using **Flutter** and **Django**, enabling users to securely track, visualize, and synchronize their financial data across multiple devices.
- **Robust API & Backend Architecture:** Designed a scalable RESTful API with **Django REST Framework (DRF)** and **PostgreSQL**, implementing complex query filtering, full-text search, and pagination to optimize data retrieval performance.
- **Secure Authentication:** Implemented stateless, secure user authentication using **JSON Web Tokens (JWT)**, incorporating automated token refresh logic within the mobile client (using **Dio** interceptors) for a seamless user experience.
- **Complex Data Processing:** Developed a bulk transaction ingestion feature capable of parsing, validating, and importing spreadsheet data (XLS/XLSX/CSV) utilizing `openpyxl` and `xlrd`, significantly accelerating data onboarding for users.
- **Advanced UI/UX & State Management:** Built a responsive, state-driven mobile interface with **Riverpod**, featuring interactive financial charts (`fl_chart`), dynamic Dark/Light theme switching, and real-time UI updates.
- **Deployment & Release Pipeline:** Successfully deployed the backend infrastructure on **Railway** utilizing Gunicorn and Whitenoise, and established a streamlined release pipeline for generating and testing production-ready Android APKs.

---

## Technical Skills Highlighted

- **Programming Languages:** Python (3.11+), Dart (3.3+), SQL
- **Frontend / Mobile:** Flutter (3.19+), Riverpod (State Management), Dio (HTTP Networking), fl_chart (Data Visualization)
- **Backend / API:** Django 5, Django REST Framework (DRF), SimpleJWT, openpyxl/xlrd (Data Parsing)
- **Database:** PostgreSQL (Production), SQLite (Development)
- **DevOps & Deployment:** Railway (PaaS), Gunicorn, Whitenoise, Git, Environment variables management (.env)

---

## Core Logic & Software Concepts Demonstrated
*If you need to discuss the project in an interview, here are the complex logical concepts you implemented:*

1. **Stateless Authentication Flow:** Securely managing Access and Refresh tokens between the Flutter client and Django backend, ensuring the user stays logged in without compromising security.
2. **Data Serialization & Validation:** Writing logic to convert complex database models into JSON, and strictly validating incoming data streams (such as handling edge cases during bulk Excel uploads).
3. **Reactive State Management:** Using Riverpod to ensure the UI reacts instantly to backend changes (like adding a new transaction) without requiring unnecessary, redundant API calls.
4. **Cloud Synchronization:** Handling multiuser capabilities by linking transactions to specific users and syncing their private data to a centralized PostgreSQL database in the cloud.
5. **API Filtering & Pagination:** Managing large financial datasets efficiently by querying only what the user is currently viewing (e.g., fetching 6-month trends or paginated monthly data).

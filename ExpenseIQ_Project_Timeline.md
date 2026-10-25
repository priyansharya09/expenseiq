# ExpenseIQ Development Timeline

This document outlines the chronological development of the ExpenseIQ project from its foundation to its current state, as well as a roadmap of what remains to be done.

## 🚀 Development Timeline

### Phase 1: Foundation & Core Features (April 2026 - May 2026)
*   **Project Initialization:** Set up the Django backend and Flutter mobile application repositories.
*   **Database Design:** Defined `Transaction` and `Category` models using SQLite for local development.
*   **API Foundation:** Created basic REST API endpoints using Django REST Framework for CRUD operations on expenses.
*   **Mobile UI Basics:** Built the foundational Flutter screens, including the Dashboard and Transactions list.

### Phase 2: Authentication & Data Integrity (Early to Mid-June 2026)
*   **User Authentication:** Implemented stateless JWT (JSON Web Token) authentication (Login/Register functionality).
*   **Category Management:** Built the category dropdown UI and resolved backend pagination issues, ensuring accurate data retrieval for the "Add Transaction" screen.
*   **Bug Fixes:** Resolved user registration failures and improved overall API error handling.

### Phase 3: Advanced Features & UI/UX Polish (Late June 2026)
*   **Bulk Data Ingestion:** Engineered the bulk transaction upload API utilizing `openpyxl` and `xlrd` to parse, validate, and import XLS/CSV spreadsheets.
*   **Theme Switching:** Implemented responsive Light and Dark modes in the Flutter app for a premium user experience.
*   **Data Validation:** Standardized the required fields (Date, Name, Amount, Type) for the bulk upload feature and optimized the backend serializers to handle errors gracefully.

### Phase 4: Multiuser Scaling & Cloud Sync (July 2026)
*   **Multiuser Architecture:** Transitioned the local-only data model to a production-ready multiuser platform, ensuring users' financial records are strictly isolated.
*   **Cloud Data Synchronization:** Implemented real-time data fetching and synchronization using Riverpod for state management and Dio for seamless API requests.
*   **Split Functionality:** Developed and tested the "Split" expense logic, allowing users to divide transactions.
*   **Release Prep:** Defined the release strategy and successfully built the first Android APK for physical device testing.

### Phase 5: Production Deployment (Late July 2026 - August 2026)
*   **Database Migration:** Transitioned from local SQLite to a production **PostgreSQL** database.
*   **Railway Deployment:** Configured the backend for deployment on Railway (setting up `Procfile`, Gunicorn, `runtime.txt`, and `railway.json`).
*   **Environment Configuration:** Finalized environment variables, static file serving via Whitenoise, and dynamic port assignments for the live production environment.

---

## 🚧 Roadmap: What is Remaining to be Done?

While the core application is fully functional, deployed, and tested, the following features are excellent next steps to make the project even more robust (great for future resume updates):

### 1. Advanced Financial Features
*   **Budgeting System:** Allow users to set monthly limits for specific categories (e.g., $300 for Food) and provide visual progress bars/warnings.
*   **Export Functionality:** Give users the ability to export their transaction history as PDF or CSV files directly from the mobile app (currently, it only supports *importing* data).
*   **Recurring Transactions:** Implement support for automatically logging fixed monthly expenses (e.g., Rent, Netflix subscriptions).

### 2. User Engagement & Security
*   **Push Notifications:** Integrate Firebase Cloud Messaging (FCM) to send daily reminders to log expenses or alert users when they are nearing their budget limits.
*   **Biometric Authentication:** Add FaceID/Fingerprint login to the Flutter app for an extra layer of privacy and security.

### 3. Production & Release Polish
*   **Official App Store Publication:** Transition from generating standalone APKs to building signed Android App Bundles (AAB) and iOS IPAs for publishing to the Google Play Store and Apple App Store.
*   **Automated Testing (CI/CD):** Set up GitHub Actions to automatically run your Flutter widget tests and Django unit tests every time you push code to GitHub.

# ExpenseIQ System Architecture & Flowcharts

This document provides visual flowcharts explaining the architecture, data flow, and key processes of the ExpenseIQ platform. You can use these diagrams to explain the system design in interviews or documentation.

## 1. High-Level System Architecture
This flowchart shows how the different technologies interact with each other, from the user's phone to the cloud database.

```mermaid
graph TD
    User([User]) -->|Interacts with UI| Flutter[Flutter Mobile App]
    
    subgraph Frontend [Mobile Client - Dart/Flutter]
        Flutter -->|UI Triggers State Changes| Riverpod[Riverpod State Management]
        Riverpod -->|Caches Data & Updates UI| Flutter
        Riverpod -->|Initiates HTTP Requests| Dio[Dio HTTP Client]
    end
    
    Dio <-->|JSON over HTTPS + JWT| API[Railway Hosted API]

    subgraph Backend [Backend Server - Python/Django]
        API --> DRF[Django REST Framework]
        DRF -->|Authenticates| Auth[SimpleJWT Authentication]
        DRF -->|Business Logic & Validation| Views[Django Views / Serializers]
        Views <-->|Queries| Models[Django ORM Models]
    end

    Models <-->|Read/Write SQL| DB[(PostgreSQL Database)]
```

---

## 2. Stateless Authentication Flow (JWT)
This sequence diagram explains the logic behind your stateless login system, specifically how the Flutter app handles expired tokens seamlessly without logging the user out.

```mermaid
sequenceDiagram
    participant App as Flutter App (Dio)
    participant API as Django API
    
    App->>API: POST /api/auth/login/ (Username & Password)
    API-->>App: 200 OK (Returns Access & Refresh Tokens)
    App->>App: Store tokens securely locally
    
    App->>API: GET /api/transactions/ (Header: Bearer {Access Token})
    API-->>App: 200 OK (Returns Data)
    
    Note over App,API: Time passes... Access Token expires
    
    App->>API: GET /api/transactions/ (Header: Bearer {Expired Access Token})
    API-->>App: 401 Unauthorized (Token Expired)
    
    Note over App: Dio Interceptor catches 401 error
    
    App->>API: POST /api/auth/refresh/ (Sends Refresh Token)
    API-->>App: 200 OK (Returns NEW Access Token)
    
    Note over App: Dio Interceptor automatically retries original request
    
    App->>API: GET /api/transactions/ (Header: Bearer {NEW Access Token})
    API-->>App: 200 OK (Returns Data successfully)
```

---

## 3. Bulk Upload Process Flow
This diagram details the logic behind the complex Bulk Upload feature, tracking the lifecycle of an Excel/CSV file from the user to the database.

```mermaid
sequenceDiagram
    participant U as User
    participant App as Flutter App
    participant API as Django API
    participant Parser as openpyxl / xlrd
    participant DB as PostgreSQL
    
    U->>App: Selects XLS/CSV file from device
    App->>API: POST /api/transactions/bulk-upload/ (Multipart Form Data)
    
    API->>Parser: Load file into memory stream
    Parser-->>API: Extract rows & column headers
    
    loop For Each Row
        API->>API: Validate required fields (Date, Amount, Type)
        API->>API: Map Category name to DB Category ID
    end
    
    alt Validation Failed
        API-->>App: 400 Bad Request (Details of failed rows)
        App-->>U: Shows error message & exact line of failure
    else Validation Passed
        API->>DB: Bulk insert all valid transactions
        DB-->>API: Insert Successful
        API-->>App: 201 Created (Success Message)
        App-->>U: Shows Success UI & Refreshes Dashboard
    end
```

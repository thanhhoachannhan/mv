# 🧩 E-commerce Multi-Vendor Microservice System - Complete Specification

> **MỤC ĐÍCH:** File này là specification đầy đủ để AI agent có thể xây dựng toàn bộ hệ thống e-commerce multi-vendor microservice từ đầu đến cuối. Mọi chi tiết về kiến trúc, API, database, deployment đều được mô tả rõ ràng.

---

## 🤖 HOW AI AGENT SHOULD USE THIS FILE

### ⚡ QUICK START (Read This First!)

**What you're building:**
- E-commerce multi-vendor platform (like Shopify/Etsy)
- Microservices architecture (User, Product, Order, Notification)
- 2-tier API Gateway (Nginx + FastAPI Gateway Service)
- Frontend (Next.js + Redux Toolkit)

**How to work:**
1. **Read** "System Architecture" (5 minutes) → Understand big picture
2. **Read** "DDD Architecture" (10 minutes) → Understand patterns
3. **Go to** "Implementation Checklist" section
4. **Follow** Step 1 → Step 9 strictly
5. **Check off** each item when done: `- [ ]` → `- [x]`
6. **Report** progress after each step

---

### 📋 CHECKLIST-DRIVEN DEVELOPMENT (MUST FOLLOW!)

```
┌────────────────────────────────────────────────────────────┐
│  CORE PRINCIPLE: Checklist là nguồn chân lý duy nhất!      │
│  Làm theo checklist, không tự ý sửa đổi thứ tự!           │
└────────────────────────────────────────────────────────────┘

WORKFLOW for each checklist item:

- [ ] 1. READ item requirements
- [ ] 2. CROSS-REFERENCE with relevant sections (DB Schema, API Endpoints, etc.)
- [ ] 3. UNDERSTAND logic flow (Input → Process → Output)
- [ ] 4. GENERATE CODE based on requirements
- [ ] 5. WRITE TESTS immediately (unit/integration/e2e)
- [ ] 6. RUN TESTS: `pytest` hoặc `npm test`
- [ ] 7. VERIFY: All tests PASS ✅
- [ ] 8. CHECK OFF item: - [x] Item name
- [ ] 9. REPORT: "Completed Step X.Y - Item name"
- [ ] 10. PROCEED to next item

⚠️  CRITICAL RULES:
  - NEVER skip items
  - NEVER skip tests
  - NEVER proceed if tests fail
  - ALWAYS check off completed items
  - ALWAYS verify before moving on
```

---

### 📖 FILE STRUCTURE & CROSS-REFERENCE GUIDE

**Section Map:**

| Section | Purpose | When to Use |
|---------|---------|-------------|
| **System Architecture** | Overview, diagrams | Start here - understand big picture |
| **API Gateway Layer** | Gateway requirements | Implementing Step 7 (Gateway) |
| **Project Structure** | Folder organization | Creating project structure |
| **Services Specification** | Service responsibilities | Understanding what each service does |
| **DDD Architecture** | DDD patterns, layers | Implementing backend services (Steps 3-6) |
| **Database Schema** | Tables, relationships | Creating models & migrations |
| **API Endpoints** | Request/Response specs | Implementing API routes |
| **Frontend Implementation** | React/Redux patterns | Implementing Step 8 (Frontend) |
| **Event-Driven Communication** | RabbitMQ events | Implementing messaging |
| **Coding Principles** | Code standards | Reference while coding |
| **Testing Strategy** | Test requirements | Writing tests for each component |
| **Implementation Checklist** | STEP-BY-STEP GUIDE | **PRIMARY WORKFLOW - Follow this!** |

**Cross-reference workflow:**
```
Example: Implementing User Service (Step 3)
  
  1. Go to Implementation Checklist → Step 3
  2. Read Step 3.1: Domain Layer
  3. Cross-reference:
     → "DDD Architecture" section for Entity/VO patterns
     → "Database Schema" for users table structure
     → "API Endpoints" for User API requirements
     → "Testing Strategy" for test requirements
  4. Implement based on requirements
  5. Test according to testing strategy
  6. Check off items
  7. Move to Step 3.2
```

---

### ⚙️ INFORMATION FORMAT

**This file contains REQUIREMENTS, not implementation code:**

✅ **What you'll find:**
- Requirements (WHAT to build)
- Logic flows (INPUT → PROCESS → OUTPUT)
- Data structures (models, schemas)
- API contracts (request/response formats)
- Business rules (validation, calculations)
- Test requirements (what to test)

❌ **What you WON'T find:**
- Complete implementation code (generate yourself!)
- Copy-paste Python/TypeScript files
- Detailed class implementations (except examples)

✅ **How to use:**
- Read requirements → Understand logic → Generate code
- Use examples as reference, not copy-paste
- Follow patterns, adapt to context

---

### 📊 PROGRESS TRACKING & REPORTING

**AI Agent MUST report progress:**

**After completing each sub-step:**
```
✅ Completed Step X.Y - [Item name]
   - Created: [list of files]
   - Tests: [test results]
   - Status: ✅ PASS / ❌ FAIL
   - Next: Step X.(Y+1)
```

**Example report:**
```
✅ Completed Step 3.1 - Domain Layer (User Entity)
   - Created:
     • services/user-service/app/domain/entities/user.py
     • services/user-service/app/domain/value_objects/email.py
     • services/user-service/app/domain/value_objects/password.py
   - Tests: pytest tests/unit/domain/ -v
     • test_user_entity.py: 8/8 passed ✅
     • test_email_vo.py: 5/5 passed ✅
     • test_password_vo.py: 6/6 passed ✅
   - Status: ✅ ALL TESTS PASS
   - Next: Step 3.2 - Application Layer
```

**After completing each major step:**
```
🎉 Completed Step X - [Service Name]
   - Total files: [count]
   - Test coverage: [percentage]
   - Health check: ✅ /health returns 200
   - Manual test: ✅ Service running on port XXXX
   - Status: ✅ READY
   - Next: Step X+1
```

**Checklist format in file:**
```markdown
- [ ] Item to do
- [x] Completed item ✅
- [!] Failed item (needs fix) ❌
```

**At end of session:**
```
📊 OVERALL PROGRESS:
   Step 1: ✅ DONE
   Step 2: ✅ DONE
   Step 3: ✅ DONE (20/20 items)
   Step 4: 🔄 IN PROGRESS (15/25 items)
   Step 5-9: ⏳ PENDING
   
   Total: 35/100 items (35%)
```

---

## 📋 TABLE OF CONTENTS

**🚀 Must-Read First:**
- [How AI Agent Should Use This File](#-how-ai-agent-should-use-this-file)
- [Implementation Checklist](#-implementation-checklist-for-ai-agent) ← **PRIMARY GUIDE**

**📐 Architecture & Design:**
1. [Tech Stack](#-tech-stack)
2. [System Architecture](#-system-architecture)
3. [API Gateway Layer](#-api-gateway-layer-2-tier-architecture)
4. [Project Structure](#-project-structure)
5. [Services Specification](#-services-specification)
6. [Domain-Driven Design (DDD) Architecture](#-domain-driven-design-ddd-architecture)

**💾 Data & API:**
7. [Database Schema](#-database-schema)
8. [API Endpoints](#-api-endpoints)

**🎨 Frontend & Features:**
9. [Frontend Implementation](#-frontend-implementation-nextjs--shadcnui)
10. [Event-Driven Communication](#-event-driven-communication)
11. [Authentication & Authorization](#-authentication--authorization)
12. [File Storage](#-file-storage)

**🔧 Operations:**
13. [Monitoring & Logging](#-monitoring--logging)
14. [Docker Configuration](#-docker-configuration)
15. [Development Workflow](#-development-workflow)

**📝 Standards & Best Practices:**
16. [Coding Principles & Guidelines](#-coding-principles--guidelines)
17. [Testing Strategy](#-testing-strategy)
18. [Security Requirements](#-security-requirements)
19. [Error Handling](#-error-handling)
20. [Deployment](#-deployment)

---

## 📊 EXECUTIVE SUMMARY

**System:** E-commerce Multi-Vendor Microservices Platform  
**Architecture:** 4 Backend Services + 2-Tier API Gateway + Frontend  
**Tech:** FastAPI (Backend) + FastAPI (Gateway) + Next.js (Frontend) + PostgreSQL + Redis + RabbitMQ + MinIO + Nginx

**Services (4):**
1. **User Service** (Port 8001) - Authentication, user management, RBAC
2. **Product Service** (Port 8002) - Product CRUD, categories, image upload
3. **Order Service** (Port 8003) - Order management, multi-vendor splitting
4. **Notification Service** (Port 8004) - Email notifications via RabbitMQ

**Gateway (2-Tier):**
1. **Nginx (Layer 1)** - Entry point, SSL, rate limiting, static files
2. **API Gateway Service (Layer 2)** - Auth, routing, circuit breaker, API composition

**Frontend:**
- **Next.js 14** (App Router) + **Shadcn/UI** + **Tailwind CSS**
- **Redux Toolkit** (state management) + **Redux Persist**
- Shop UI, Vendor Dashboard, Admin Panel

**Key Patterns:**
- ✅ DDD Architecture (4 layers: Domain → Application → Infrastructure → API)
- ✅ Event-Driven (RabbitMQ for async communication)
- ✅ Repository Pattern (abstract data access)
- ✅ Circuit Breaker & Retry (fault tolerance)
- ✅ CQRS (separate read/write models when needed)

**Implementation:** 9 Steps (see "Implementation Checklist" section)

---

## 🧱 Tech Stack

### Frontend
- **Framework:** Next.js 14+ (App Router)
- **Language:** TypeScript 5+
- **UI Library:** Shadcn/UI (Radix UI primitives)
- **Styling:** Tailwind CSS 3+
- **State Management:** Redux Toolkit 2+ + React Redux 9+
- **State Persistence:** Redux Persist 6+
- **Form Handling:** React Hook Form + Zod
- **HTTP Client:** Axios
- **Icons:** Lucide React
- **Charts:** Recharts

### Backend
- **Language:** Python 3.11+
- **Framework:** FastAPI 0.100+
- **Dependency Management:** uv (fast Python package manager)
- **ASGI Server:** Uvicorn
- **Validation:** Pydantic v2
- **ORM:** SQLAlchemy 2.0+
- **Migrations:** Alembic

### Infrastructure
- **Database:** PostgreSQL 15+
- **Cache:** Redis 7+
- **Object Storage:** MinIO (S3-compatible)
- **Message Broker:** RabbitMQ 3.12+
- **Reverse Proxy:** Nginx (Layer 1 - Entry point)
- **API Gateway:** FastAPI Service (Layer 2 - Logic, Auth, Routing)
- **Container:** Docker 24+ & Docker Compose v2

### Observability
- **Metrics:** Prometheus 2.45+
- **Visualization:** Grafana 10+
- **Health Checks:** FastAPI built-in + custom endpoints
- **Logging:** 
  - Development: Python logging (JSON format to stdout)
  - Production: Grafana Loki (centralized logging)

### Security
- **Authentication:** JWT (PyJWT)  
- **Password Hashing:** bcrypt
- **CORS:** fastapi.middleware.cors
- **Rate Limiting:** slowapi

### Testing
- **Framework:** pytest + pytest-asyncio
- **HTTP Client:** httpx
- **Coverage:** pytest-cov
- **E2E Testing:** Playwright (optional)

---

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────┐
│                    Users/Browser                     │
│              (Web, Mobile, Third-party)              │
└──────────────────────┬──────────────────────────────┘
                       │ HTTPS (Port 443)
                       v
┌─────────────────────────────────────────────────────┐
│                   NGINX (Layer 1)                    │
│                  Reverse Proxy                       │
│ ┌─────────────────────────────────────────────────┐ │
│ │  NGINX RESPONSIBILITIES:                        │ │
│ │  • SSL/TLS Termination                          │ │
│ │  • Static File Serving                          │ │
│ │  • Basic Rate Limiting (DDoS protection)        │ │
│ │  • Load Balancing                               │ │
│ │  • Gzip Compression                             │ │
│ └─────────────────────────────────────────────────┘ │
└─────────┬───────────────────────────────────────────┘
          │
          ├──────────────────┬────────────────┐
          │ (Frontend)       │ (API requests) │
          v                  v                │
┌─────────────────┐  ┌──────────────────────────────────┐
│   Frontend      │  │   API GATEWAY SERVICE (Layer 2)  │
│   (Next.js)     │  │        FastAPI (Port 8000)       │
│   Port: 3000    │  │ ┌──────────────────────────────┐ │
│                 │  │ │  GATEWAY RESPONSIBILITIES:   │ │
│ - Shop UI       │  │ │  • JWT Validation            │ │
│ - Dashboard     │  │ │  • Authorization & RBAC      │ │
│ - Auth UI       │  │ │  • Dynamic Routing           │ │
└─────────────────┘  │ │  • API Composition           │ │
                     │ │  • Request Transformation    │ │
                     │ │  • Circuit Breaker & Retry   │ │
                     │ │  • Request Validation        │ │
                     │ │  • Policy Enforcement        │ │
                     │ │  • Centralized Logging       │ │
                     │ │  • Service Discovery         │ │
                     │ └──────────────────────────────┘ │
                     └──────────┬───────────────────────┘
                                │ (Routes to services)
                     ┌──────────┴──────────┬──────────┐
                     v                     v          v
           ┌──────────────────────────────────────────────┐
           │         Backend Microservices                │
           │                                              │
           │  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
           │  │   User   │  │ Product  │  │  Order   │  │
           │  │ Service  │  │ Service  │  │ Service  │  │
           │  │  :8001   │  │  :8002   │  │  :8003   │  │
           │  └────┬─────┘  └────┬─────┘  └────┬─────┘  │
           │       │             │             │         │
           │  ┌────┴─────────────┴─────────────┴─────┐  │
           │  │     Notification Service             │  │
           │  │            :8004                      │  │
           │  └──────────────┬───────────────────────┘  │
           └─────────────────┼──────────────────────────┘
                             │
                             v
           ┌─────────────────────────────────────────────┐
           │                RabbitMQ                     │
           │  (Event Bus: order.created, payment, etc)   │
           │  - Topic Exchange                           │
           │  - Durable Queues                           │
           └─────────────────────────────────────────────┘

Database Layer (Postgres):
┌──────────┐  ┌──────────┐  ┌──────────┐
│  user_db │  │product_db│  │ order_db │
│          │  │          │  │          │
│ - users  │  │ -products│  │ - orders │
│ - vendors│  │ -category│  │ -order_  │
│          │  │ - images │  │   items  │
└──────────┘  └──────────┘  └──────────┘

Storage & Cache:
┌──────────────┐  ┌──────────────┐
│    MinIO     │  │    Redis     │
│   (Port 9000)│  │  (Port 6379) │
│              │  │              │
│ - products/  │  │ - Sessions   │
│ - avatars/   │  │ - Cache      │
│ - documents/ │  │ - Cart data  │
└──────────────┘  └──────────────┘

Monitoring & Observability:
┌──────────────┐  ┌──────────────┐
│  Prometheus  │  │   Grafana    │
│  (Port 9090) │  │  (Port 3000) │
│              │  │              │
│ - Metrics    │←─│ - Dashboards │
│ - Alerts     │  │ - Panels     │
└──────────────┘  └──────────────┘
```

### Communication Patterns

1. **External → Nginx → API Gateway → Services:**
   - Client → Nginx (SSL, rate limiting) → API Gateway Service → Backend Services
   - Nginx: Entry point, basic protection
   - API Gateway: Authentication, authorization, routing, policies
   - All external traffic goes through this 2-layer gateway

2. **Synchronous (REST API):**
   - API Gateway → Services: HTTP/REST với circuit breaker
   - Service → Service: Internal HTTP calls (khi cần thiết)
   - Timeout và retry policies

3. **Asynchronous (Message Queue):**
   - Service → RabbitMQ → Service: Event-driven
   - Example: Order Service publish "order.created" → Notification Service consume

4. **Caching Strategy:**
   - Redis cache cho: user sessions, product catalog, frequently accessed data
   - TTL: 5-60 minutes tùy loại data
   - Gateway cache cho repeated requests

---

## 🌐 API Gateway Layer (2-Tier Architecture)

> **Kiến trúc:** Nginx (Layer 1 - Entry) + API Gateway Service FastAPI (Layer 2 - Logic)

### Gateway Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         LAYER 1: NGINX                           │
│                      (Entry Point / Proxy)                       │
├─────────────────────────────────────────────────────────────────┤
│  • SSL/TLS Termination (HTTPS)                                  │
│  • Static File Serving (images, CSS, JS)                        │
│  • Basic Rate Limiting (DDoS protection)                        │
│  • Load Balancing (multiple gateway instances)                  │
│  • Gzip Compression                                              │
│  • Request forwarding to API Gateway Service                    │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP (internal)
                         v
┌─────────────────────────────────────────────────────────────────┐
│              LAYER 2: API GATEWAY SERVICE (FastAPI)              │
│                      (Port 8000 / :8000)                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │            REQUEST PROCESSING PIPELINE                   │  │
│  │                                                           │  │
│  │  1. Request Logging & Correlation ID                     │  │
│  │  2. JWT Token Validation (signature, expiration)         │  │
│  │  3. Extract User Context (user_id, role, permissions)    │  │
│  │  4. Authorization Check (RBAC)                           │  │
│  │  5. Request Schema Validation (Pydantic)                 │  │
│  │  6. Policy Enforcement (custom business rules)           │  │
│  │  7. Service Discovery & Dynamic Routing                  │  │
│  │  8. Request Transformation (headers, body)               │  │
│  │  9. Circuit Breaker Check                                │  │
│  │  10. Forward to Backend Service (httpx async)            │  │
│  │  11. Response Aggregation (API Composition if needed)    │  │
│  │  12. Response Transformation                             │  │
│  │  13. Response Caching (optional)                         │  │
│  │  14. Response Logging                                    │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────────┐  │
│  │   Monitoring   │  │   Metrics      │  │   API Docs       │  │
│  │   & Logging    │  │  (Prometheus)  │  │  (Swagger UI)    │  │
│  │   /health      │  │   /metrics     │  │    /docs         │  │
│  └────────────────┘  └────────────────┘  └──────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │ Routes to:
          ┌──────────────┼──────────────┬──────────────┐
          v              v              v              v
    ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
    │   User   │  │ Product  │  │  Order   │  │Notifica- │
    │ Service  │  │ Service  │  │ Service  │  │   tion   │
    │  :8001   │  │  :8002   │  │  :8003   │  │  :8004   │
    └──────────┘  └──────────┘  └──────────┘  └──────────┘
```

**Nginx Configuration (Simple):**

```nginx
# infra/docker/nginx/nginx.conf
worker_processes auto;
error_log /var/log/nginx/error.log warn;

events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    
    # Logging
    log_format json_combined escape=json '{'
        '"time":"$time_iso8601",'
        '"method":"$request_method",'
        '"uri":"$request_uri",'
        '"status":$status,'
        '"response_time":$request_time,'
        '"client_ip":"$remote_addr"'
    '}';
    
    access_log /var/log/nginx/access.log json_combined;
    
    # Performance
    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    
    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_types text/plain text/css application/json application/javascript;
    
    # Rate limiting zones
    limit_req_zone $binary_remote_addr zone=general:10m rate=100r/s;
    limit_req_zone $binary_remote_addr zone=auth:10m rate=5r/m;
    
    include /etc/nginx/conf.d/*.conf;
}
```

```nginx
# infra/docker/nginx/default.conf
# Upstream: API Gateway Service
upstream api_gateway {
    least_conn;
    server api-gateway:8000 max_fails=3 fail_timeout=30s;
}

# Upstream: Frontend
upstream frontend {
    server frontend:3000;
}

server {
    listen 80;
    server_name localhost;
    client_max_body_size 10M;
    
    # Frontend (static files và SSR)
    location / {
        proxy_pass http://frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
    
    # API Gateway - Auth endpoints (stricter rate limit)
    location /api/v1/auth {
        limit_req zone=auth burst=10 nodelay;
        proxy_pass http://api_gateway;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # API Gateway - All other API requests
    location /api/v1/ {
        limit_req zone=general burst=50 nodelay;
        proxy_pass http://api_gateway;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # Health check
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }
}
```

**Vai trò của Nginx:**
- ✅ Entry point cho tất cả requests
- ✅ SSL/TLS termination (production)
- ✅ Serve static files (images, CSS, JS từ frontend)
- ✅ Basic DDoS protection (rate limiting by IP)
- ✅ Load balance API Gateway instances (khi scale)
- ✅ Gzip compression
- ❌ KHÔNG handle authentication (forward to API Gateway)
- ❌ KHÔNG handle routing logic (forward to API Gateway)

---

### Layer 2: API Gateway Service (FastAPI) - Requirements & Logic

**Project Structure:**
```
infra/gateway/
├── app/
│   ├── main.py                    # FastAPI app setup
│   ├── config.py                  # Settings (JWT, service URLs, timeouts)
│   ├── middleware/
│   │   ├── auth.py                # JWT validation
│   │   └── logging.py             # Request/response logging
│   ├── routes/
│   │   ├── proxy.py               # Proxy to backend services
│   │   └── composition.py         # API composition
│   ├── services/
│   │   ├── http_client.py         # HTTP client with retry
│   │   └── circuit_breaker.py     # Circuit breaker
│   └── models/
│       └── responses.py           # Response models
├── tests/
├── Dockerfile
├── pyproject.toml
└── run.sh
```

#### Components Requirements:

**1. app/main.py - FastAPI Application Setup**
- Initialize FastAPI app
- Add CORS middleware (allow localhost:3000)
- Add custom middleware: AuthMiddleware, LoggingMiddleware
- Register routers: proxy, composition
- Setup Prometheus instrumentation `/metrics`
- Health check endpoint `/health`
- Global exception handler

**2. app/config.py - Configuration Settings**
```
Settings:
- JWT_SECRET_KEY: str (same as User Service)
- JWT_ALGORITHM: str = "HS256"
- USER_SERVICE_URL: str = "http://user-service:8001"
- PRODUCT_SERVICE_URL: str = "http://product-service:8002"
- ORDER_SERVICE_URL: str = "http://order-service:8003"
- CIRCUIT_BREAKER_THRESHOLD: int = 5
- CIRCUIT_BREAKER_TIMEOUT: int = 30
- MAX_RETRIES: int = 3
- RETRY_BACKOFF: float = 1.0
- CORS_ORIGINS: List[str]
```

**3. app/middleware/auth.py - Authentication & Authorization**

**AuthMiddleware Logic:**
```
Input: HTTP Request with Authorization header
Process:
  1. Check if path in PUBLIC_PATHS → Skip auth
  2. Extract JWT from "Bearer <token>"
  3. Validate JWT (signature, expiration) using pyjwt
  4. Extract payload: user_id, role, email
  5. Add to request.state
Output:
  - Success: Continue to next middleware
  - Failure: Return 401 Unauthorized
```

**require_role() Decorator:**
```
Input: allowed_roles (tuple)
Logic:
  - Check request.state.user_role in allowed_roles
  - If not → Raise 403 Forbidden
Usage: @require_role("vendor", "admin")
```

**Public Paths (no auth):**
- /api/v1/auth/login, /api/v1/auth/register
- /api/v1/products (GET only)
- /health, /metrics, /docs

**4. app/middleware/logging.py - Request/Response Logging**

**LoggingMiddleware Logic:**
```
Input: HTTP Request
Process:
  1. Generate correlation ID (UUID)
  2. Add to request.state.request_id
  3. Log request: {event, request_id, method, path, client_ip}
  4. Process request
  5. Log response: {event, request_id, status_code, duration_ms}
  6. Add X-Request-ID to response headers
Output: Response with correlation ID header
```

**5. app/services/circuit_breaker.py - Circuit Breaker Pattern**

**CircuitBreaker Logic:**
```
States: CLOSED (normal) | OPEN (failing) | HALF_OPEN (testing)

can_request(service_name) → bool:
  - CLOSED → return True
  - OPEN → Check timeout → HALF_OPEN if elapsed → return True/False
  - HALF_OPEN → return True

record_success(service_name):
  - HALF_OPEN → CLOSED
  - Reset failure_count = 0

record_failure(service_name):
  - Increment failure_count
  - If failure_count >= threshold → OPEN circuit
```

**Configuration:**
- Threshold: 5 consecutive failures
- Timeout: 30 seconds (wait before retry)

**6. app/services/http_client.py - HTTP Client with Retry**

**ServiceClient.request() Logic:**
```
Input: method, service_name, service_url, path, headers, json, params
Process:
  1. Check circuit_breaker.can_request(service_name)
     - If circuit OPEN → Raise exception (fail fast)
  2. Retry loop (max 3 attempts):
     a. Make HTTP request using httpx.AsyncClient
     b. Success → record_success() → Return response
     c. Failure (Timeout/ConnectError) → record_failure()
     d. Exponential backoff: sleep(1s, 2s, 4s)
  3. After max retries → Raise exception
Output: httpx.Response or Exception
```

**Timeout:** 10s total, 5s connect

**7. app/routes/proxy.py - Proxy Routes to Backend Services**

**Proxy Endpoints:**
```
/auth/{path:path} → User Service (all methods)
/users/{path:path} → User Service (all methods)
/products → Product Service (GET - public)
/products/{path:path} → Product Service (POST/PUT/DELETE - vendor/admin only)
/categories/{path:path} → Product Service
/orders/{path:path} → Order Service
```

**proxy_request() Logic:**
```
Input: service_name, path, request
Process:
  1. Get service_url from SERVICE_MAP
  2. Prepare headers:
     - Forward all request headers
     - Add: X-User-ID, X-User-Role, X-User-Email, X-Request-ID
  3. Get request body (if any)
  4. Call service_client.request()
  5. Return JSONResponse with status + content + headers
  6. Handle exceptions → 503 Service Unavailable
Output: JSONResponse
```

**8. app/routes/composition.py - API Composition**

**GET /orders/{order_id}/details Logic:**
```
Input: order_id, user context (from request.state)
Process:
  1. Call Order Service → Get order data
  2. Extract product_ids from order items
  3. Call Product Service → Get products (parallel if possible)
  4. Call User Service → Get customer data
  5. Combine: order + customer + items_with_product_details
  6. Handle partial failures gracefully
Output: Aggregated data {order, customer, items_with_details}
```

**9. Dependencies (pyproject.toml):**
```
- fastapi, uvicorn[standard]
- httpx (async HTTP client)
- pyjwt (JWT validation)
- pydantic-settings (config management)
- prometheus-fastapi-instrumentator (metrics)
```

**10. Dockerfile:**
- Base: python:3.11-slim
- Use uv for package management
- Port: 8000
- Health check: GET /health

---

### Gateway Service Responsibilities Summary:

✅ **JWT Validation** - Extract & validate tokens, user context  
✅ **Authorization (RBAC)** - Check roles via decorator  
✅ **Dynamic Routing** - SERVICE_MAP + proxy_request()  
✅ **Circuit Breaker** - Fail fast pattern  
✅ **Retry Logic** - Exponential backoff (3 attempts)  
✅ **Request Transformation** - Add X-User-* headers  
✅ **API Composition** - Aggregate multi-service data  
✅ **Centralized Logging** - Correlation IDs  
✅ **Metrics** - Prometheus instrumentation  
✅ **Health Checks** - /health endpoint

---

## 📁 Project Structure

```
ecommerce-microservices/
├── apps/
│   └── web/                           # Frontend Next.js app
│       ├── src/
│       │   ├── app/
│       │   │   ├── (auth)/
│       │   │   │   ├── login/
│       │   │   │   │   └── page.tsx
│       │   │   │   ├── register/
│       │   │   │   │   └── page.tsx
│       │   │   │   └── layout.tsx
│       │   │   ├── (dashboard)/
│       │   │   │   ├── dashboard/
│       │   │   │   │   └── page.tsx
│       │   │   │   ├── products/
│       │   │   │   │   ├── page.tsx
│       │   │   │   │   ├── [id]/
│       │   │   │   │   │   └── page.tsx
│       │   │   │   │   └── new/
│       │   │   │   │       └── page.tsx
│       │   │   │   ├── orders/
│       │   │   │   │   ├── page.tsx
│       │   │   │   │   └── [id]/
│       │   │   │   │       └── page.tsx
│       │   │   │   └── layout.tsx
│       │   │   ├── (shop)/
│       │   │   │   ├── page.tsx
│       │   │   │   ├── products/
│       │   │   │   │   ├── page.tsx
│       │   │   │   │   └── [slug]/
│       │   │   │   │       └── page.tsx
│       │   │   │   ├── cart/
│       │   │   │   │   └── page.tsx
│       │   │   │   ├── checkout/
│       │   │   │   │   └── page.tsx
│       │   │   │   └── layout.tsx
│       │   │   ├── api/
│       │   │   │   └── auth/
│       │   │   │       └── [...nextauth]/
│       │   │   │           └── route.ts
│       │   │   ├── layout.tsx
│       │   │   └── globals.css
│       │   ├── components/
│       │   │   ├── ui/                # Shadcn components
│       │   │   │   ├── button.tsx
│       │   │   │   ├── card.tsx
│       │   │   │   ├── input.tsx
│       │   │   │   ├── form.tsx
│       │   │   │   ├── dialog.tsx
│       │   │   │   ├── table.tsx
│       │   │   │   ├── badge.tsx
│       │   │   │   ├── avatar.tsx
│       │   │   │   ├── dropdown-menu.tsx
│       │   │   │   ├── toast.tsx
│       │   │   │   └── ...
│       │   │   ├── auth/
│       │   │   │   ├── login-form.tsx
│       │   │   │   ├── register-form.tsx
│       │   │   │   └── auth-provider.tsx
│       │   │   ├── products/
│       │   │   │   ├── product-card.tsx
│       │   │   │   ├── product-list.tsx
│       │   │   │   ├── product-form.tsx
│       │   │   │   └── product-filters.tsx
│       │   │   ├── orders/
│       │   │   │   ├── order-card.tsx
│       │   │   │   ├── order-list.tsx
│       │   │   │   └── order-details.tsx
│       │   │   ├── layout/
│       │   │   │   ├── header.tsx
│       │   │   │   ├── footer.tsx
│       │   │   │   ├── sidebar.tsx
│       │   │   │   └── navbar.tsx
│       │   │   └── shared/
│       │   │       ├── loading.tsx
│       │   │       ├── error.tsx
│       │   │       └── pagination.tsx
│       │   ├── lib/
│       │   │   ├── api/
│       │   │   │   ├── client.ts
│       │   │   │   ├── auth.ts
│       │   │   │   ├── products.ts
│       │   │   │   └── orders.ts
│       │   │   ├── hooks/
│       │   │   │   ├── use-auth.ts
│       │   │   │   ├── use-products.ts
│       │   │   │   └── use-orders.ts
│       │   │   ├── utils.ts
│       │   │   └── validations.ts
│       │   ├── types/
│       │   │   ├── api.ts
│       │   │   ├── models.ts
│       │   │   └── index.ts
│       │   └── store/
│       │       ├── index.ts           # Store configuration
│       │       └── slices/
│       │           ├── authSlice.ts   # Auth state + async thunks
│       │           └── cartSlice.ts   # Cart state + reducers
│       ├── public/
│       │   ├── images/
│       │   └── favicon.ico
│       ├── .env.local
│       ├── .eslintrc.json
│       ├── next.config.js
│       ├── tailwind.config.ts
│       ├── tsconfig.json
│       ├── package.json
│       ├── components.json        # Shadcn config
│       ├── Dockerfile
│       └── README.md
│
├── services/                          # Backend Microservices (DDD Architecture)
│   │
│   ├── user-service/
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py
│   │   │   ├── config.py
│   │   │   │
│   │   │   ├── api/                       # 🔵 API Layer (Presentation)
│   │   │   │   ├── __init__.py
│   │   │   │   ├── dependencies.py
│   │   │   │   ├── v1/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── auth.py            # Auth endpoints
│   │   │   │   │   └── users.py           # User endpoints
│   │   │   │   └── schemas/               # Request/Response DTOs
│   │   │   │       ├── __init__.py
│   │   │   │       ├── auth_schema.py
│   │   │   │       └── user_schema.py
│   │   │   │
│   │   │   ├── application/               # 🟢 Application Layer
│   │   │   │   ├── __init__.py
│   │   │   │   ├── use_cases/             # Use cases
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── register_user.py
│   │   │   │   │   ├── authenticate_user.py
│   │   │   │   │   └── update_profile.py
│   │   │   │   └── dto/                   # Application DTOs
│   │   │   │       └── user_dto.py
│   │   │   │
│   │   │   ├── domain/                    # 🔴 Domain Layer (Core)
│   │   │   │   ├── __init__.py
│   │   │   │   ├── entities/              # Rich domain entities
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── user.py
│   │   │   │   │   └── vendor_profile.py
│   │   │   │   ├── value_objects/         # Value objects
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── email.py
│   │   │   │   │   ├── password.py
│   │   │   │   │   └── role.py
│   │   │   │   ├── repositories/          # Repository interfaces
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   └── user_repository.py
│   │   │   │   ├── events/                # Domain events
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── user_registered.py
│   │   │   │   │   └── user_verified.py
│   │   │   │   └── exceptions/            # Domain exceptions
│   │   │   │       ├── __init__.py
│   │   │   │       └── user_exceptions.py
│   │   │   │
│   │   │   └── infrastructure/            # 🟡 Infrastructure Layer
│   │   │       ├── __init__.py
│   │   │       ├── persistence/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── database.py
│   │   │       │   ├── models/            # ORM models
│   │   │       │   │   ├── __init__.py
│   │   │       │   │   └── user_model.py
│   │   │       │   └── repositories/      # Repository impls
│   │   │       │       ├── __init__.py
│   │   │       │       └── user_repository_impl.py
│   │   │       ├── messaging/
│   │   │       │   ├── __init__.py
│   │   │       │   └── rabbitmq_publisher.py
│   │   │       ├── security/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── jwt_service.py
│   │   │       │   └── password_hasher.py
│   │   │       └── cache/
│   │   │           ├── __init__.py
│   │   │           └── redis_cache.py
│   │   ├── tests/
│   │   │   ├── unit/
│   │   │   │   ├── domain/
│   │   │   │   └── application/
│   │   │   ├── integration/
│   │   │   └── e2e/
│   │   ├── migrations/
│   │   │   └── alembic/
│   │   ├── Dockerfile
│   │   ├── pyproject.toml
│   │   ├── uv.lock
│   │   ├── run.sh
│   │   ├── .dockerignore
│   │   └── README.md
│   │
│   ├── product-service/                   # Same DDD structure
│   │   ├── app/
│   │   │   ├── api/                       # API Layer
│   │   │   ├── application/               # Application Layer
│   │   │   │   └── use_cases/
│   │   │   │       ├── create_product.py
│   │   │   │       ├── update_product.py
│   │   │   │       └── upload_image.py
│   │   │   ├── domain/                    # Domain Layer
│   │   │   │   ├── entities/
│   │   │   │   │   ├── product.py
│   │   │   │   │   └── category.py
│   │   │   │   ├── value_objects/
│   │   │   │   │   ├── money.py
│   │   │   │   │   ├── sku.py
│   │   │   │   │   └── inventory.py
│   │   │   │   └── repositories/
│   │   │   │       ├── product_repository.py
│   │   │   │       └── category_repository.py
│   │   │   └── infrastructure/            # Infrastructure Layer
│   │   │       ├── persistence/
│   │   │       ├── storage/               # MinIO
│   │   │       └── messaging/
│   │   ├── tests/
│   │   ├── migrations/
│   │   ├── Dockerfile
│   │   ├── pyproject.toml
│   │   ├── run.sh
│   │   └── README.md
│   │
│   ├── order-service/                     # Same DDD structure
│   │   ├── app/
│   │   │   ├── api/
│   │   │   ├── application/
│   │   │   │   └── use_cases/
│   │   │   │       ├── create_order.py
│   │   │   │       ├── update_order_status.py
│   │   │   │       └── calculate_total.py
│   │   │   ├── domain/
│   │   │   │   ├── entities/
│   │   │   │   │   ├── order.py          # Aggregate root
│   │   │   │   │   └── order_item.py     # Entity
│   │   │   │   ├── value_objects/
│   │   │   │   │   ├── money.py
│   │   │   │   │   ├── address.py
│   │   │   │   │   └── order_status.py
│   │   │   │   └── repositories/
│   │   │   │       └── order_repository.py
│   │   │   └── infrastructure/
│   │   │       ├── persistence/
│   │   │       └── messaging/
│   │   ├── tests/
│   │   ├── migrations/
│   │   ├── Dockerfile
│   │   ├── pyproject.toml
│   │   ├── run.sh
│   │   └── README.md
│   │
│   └── notification-service/              # Simpler structure (no DDD needed)
│       ├── app/
│       │   ├── __init__.py
│       │   ├── main.py
│       │   ├── config.py
│       │   ├── events/
│       │   │   ├── __init__.py
│       │   │   ├── consumer.py
│       │   │   └── handlers.py
│       │   ├── services/
│       │   │   ├── __init__.py
│       │   │   ├── email_service.py
│       │   │   └── sms_service.py
│       │   └── templates/
│       │       ├── order_confirmation.html
│       │       └── payment_success.html
│       ├── tests/
│       ├── Dockerfile
│       ├── pyproject.toml
│       ├── run.sh
│       └── README.md
│
├── infra/
│   ├── docker/
│   │   └── nginx/
│   │       ├── nginx.conf                 # Main Nginx configuration
│   │       ├── default.conf               # Server block configuration
│   │       └── Dockerfile
│   ├── gateway/                           # API Gateway Service (FastAPI)
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py                    # FastAPI app
│   │   │   ├── config.py                  # Configuration & settings
│   │   │   ├── routes/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── proxy.py               # Proxy routes to backend services
│   │   │   │   └── composition.py         # API composition endpoints
│   │   │   ├── middleware/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── auth.py                # JWT validation middleware
│   │   │   │   └── logging.py             # Request/response logging
│   │   │   ├── services/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── service_registry.py    # Service discovery
│   │   │   │   ├── http_client.py         # HTTP client with retry
│   │   │   │   └── circuit_breaker.py     # Circuit breaker implementation
│   │   │   └── models/
│   │   │       ├── __init__.py
│   │   │       └── responses.py           # Response models
│   │   ├── tests/
│   │   │   ├── unit/
│   │   │   ├── integration/
│   │   │   └── conftest.py
│   │   ├── Dockerfile
│   │   ├── pyproject.toml
│   │   ├── run.sh
│   │   └── README.md
│   ├── k8s/                        # Kubernetes manifests (optional)
│   │   ├── base/
│   │   │   ├── namespace.yaml
│   │   │   ├── configmap.yaml
│   │   │   └── secrets.yaml
│   │   ├── services/
│   │   │   ├── user-service.yaml
│   │   │   ├── product-service.yaml
│   │   │   ├── order-service.yaml
│   │   │   └── frontend.yaml
│   │   ├── ingress.yaml
│   │   └── kustomization.yaml
│   ├── terraform/                  # Infrastructure as Code (optional)
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── monitoring/
│       ├── prometheus/
│       │   ├── prometheus.yml
│       │   ├── alerts.yml
│       │   └── rules.yml
│       ├── grafana/
│       │   ├── dashboards/
│       │   │   ├── services.json
│       │   │   ├── business.json
│       │   │   └── infrastructure.json
│       │   └── datasources/
│       │       └── prometheus.yml
│       └── loki/
│           └── loki-config.yml
│
├── scripts/
│   ├── setup.sh                    # Initial setup
│   ├── deploy.sh                   # Deployment script
│   ├── backup.sh                   # Database backup
│   ├── restore.sh                  # Database restore
│   ├── seed-data.py                # Seed test data
│   └── migrate-all.sh              # Run all migrations
│
├── docs/
│   ├── architecture.md
│   ├── api/
│   │   ├── user-service.md
│   │   ├── product-service.md
│   │   ├── order-service.md
│   │   └── postman/
│   │       └── collection.json
│   ├── deployment.md
│   ├── development.md
│   └── troubleshooting.md
│
├── shared/
│   └── python/
│       ├── __init__.py
│       ├── events.py               # Event schemas
│       ├── exceptions.py           # Common exceptions
│       ├── middleware.py           # Common middleware
│       └── types.py                # Shared types
│
├── .github/                        # CI/CD
│   └── workflows/
│       ├── ci.yml
│       ├── deploy-staging.yml
│       └── deploy-production.yml
│
├── docker-compose.yml
├── docker-compose.dev.yml
├── docker-compose.prod.yml
├── Makefile
├── .env.example
├── .gitignore
├── README.md
└── LICENSE
```

---

## 🎯 Services Specification

> **Lưu ý**: Tất cả services được thiết kế theo **Domain-Driven Design (DDD)** với 4 layers: API, Application, Domain, Infrastructure. Chi tiết implementation có trong section [Domain-Driven Design](#-domain-driven-design-ddd-architecture).

### 1. User Service

**Port:** 8001  
**Database:** `user_db`  
**Architecture:** DDD (4 layers)

**Domain Concepts:**
- **Aggregates**: User (root), VendorProfile
- **Value Objects**: Email, Password, UserRole
- **Domain Events**: UserRegistered, UserVerified
- **Use Cases**: RegisterUser, AuthenticateUser, UpdateProfile

**Responsibilities:**
- User registration (vendor & customer)
- Authentication (login, logout)
- JWT token generation & validation
- User profile management
- Password reset
- Role-based access control (RBAC)

**Dependencies:**
- PostgreSQL (user data)
- Redis (session cache)
- RabbitMQ (publish user events)

**Environment Variables:**
```env
DATABASE_URL=postgresql://user:pass@postgres:5432/user_db
REDIS_URL=redis://redis:6379/0
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/
JWT_SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7
```

---

### 2. Product Service

**Port:** 8002  
**Database:** `product_db`  
**Architecture:** DDD (4 layers)

**Domain Concepts:**
- **Aggregates**: Product (root), Category
- **Value Objects**: Money, SKU, Inventory, ProductImage
- **Domain Events**: ProductCreated, ProductUpdated, ProductOutOfStock
- **Use Cases**: CreateProduct, UpdateProduct, UploadImage, ManageInventory

**Responsibilities:**
- Product CRUD (Create, Read, Update, Delete)
- Category management
- Product images upload to MinIO
- Product search & filtering
- Inventory tracking
- Vendor-specific product management

**Dependencies:**
- PostgreSQL (product data)
- Redis (product cache)
- MinIO (image storage)
- RabbitMQ (publish product events)

**Environment Variables:**
```env
DATABASE_URL=postgresql://user:pass@postgres:5432/product_db
REDIS_URL=redis://redis:6379/1
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
MINIO_BUCKET_NAME=products
MINIO_SECURE=false
```

---

### 3. Order Service

**Port:** 8003  
**Database:** `order_db`  
**Architecture:** DDD (4 layers)

**Domain Concepts:**
- **Aggregates**: Order (root with OrderItems)
- **Value Objects**: Money, Address, OrderStatus, PaymentMethod
- **Domain Events**: OrderCreated, OrderConfirmed, OrderShipped, OrderDelivered, OrderCancelled
- **Use Cases**: CreateOrder, UpdateOrderStatus, CalculateTotal, CancelOrder

**Responsibilities:**
- Order creation
- Order status management (pending, confirmed, shipped, delivered, cancelled)
- Payment processing coordination
- Order history
- Multi-vendor order splitting
- Publish order events to RabbitMQ

**Dependencies:**
- PostgreSQL (order data)
- Redis (cart cache)
- RabbitMQ (publish order events)
- User Service (verify user)
- Product Service (verify product availability)

**Environment Variables:**
```env
DATABASE_URL=postgresql://user:pass@postgres:5432/order_db
REDIS_URL=redis://redis:6379/2
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/
USER_SERVICE_URL=http://user-service:8001
PRODUCT_SERVICE_URL=http://product-service:8002
```

---

### 4. Notification Service

**Port:** 8004  
**Database:** None (stateless)  
**Architecture:** Simple layered (không cần DDD vì là supporting service đơn giản)

**Responsibilities:**
- Listen to RabbitMQ events
- Send email notifications (order confirmation, payment success, shipping updates)
- Send SMS notifications (optional)
- Log notification history

**Dependencies:**
- RabbitMQ (consume events)
- SMTP Server (email sending)
- SMS Gateway (optional)

**Environment Variables:**
```env
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@ecommerce.com
SMS_API_KEY=optional-sms-gateway-key
```

---

### 5. Frontend Application (Next.js)

**Port:** 3000  
**Framework:** Next.js 14+ (App Router)  
**UI Library:** Shadcn/UI + Tailwind CSS  
**State Management:** Redux Toolkit

**Responsibilities:**
- User interface for customers (shop, cart, checkout)
- User interface for vendors (dashboard, product management)
- User interface for admins (admin panel)
- Server-side rendering (SSR) for SEO
- Client-side routing and navigation
- Authentication UI (login, register)
- Real-time updates (optional: WebSocket)

**Key Features:**
- **Shop Pages:**
  - Homepage with featured products
  - Product listing with filters/search
  - Product detail pages
  - Shopping cart
  - Checkout flow
  
- **Authentication:**
  - Login/Register forms
  - JWT token management
  - Protected routes
  
- **Customer Dashboard:**
  - Order history
  - Order tracking
  - Profile management
  
- **Vendor Dashboard:**
  - Product management (CRUD)
  - Order management
  - Sales analytics
  - Image upload
  
- **Admin Panel:**
  - User management
  - Category management
  - System monitoring

**Tech Stack:**
- **Framework:** Next.js 14+ (with App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **UI Components:** Shadcn/UI
- **Form Handling:** React Hook Form + Zod
- **State Management:** Redux Toolkit + React Redux
- **HTTP Client:** Axios
- **Date Handling:** date-fns
- **Icons:** Lucide React
- **Charts:** Recharts (for analytics)

**Dependencies (package.json):**
```json
{
  "name": "ecommerce-web",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "typescript": "^5.4.0",
    "@radix-ui/react-avatar": "^1.0.4",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-label": "^2.0.2",
    "@radix-ui/react-select": "^2.0.0",
    "@radix-ui/react-slot": "^1.0.2",
    "@radix-ui/react-toast": "^1.1.5",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0",
    "tailwindcss-animate": "^1.0.7",
    "lucide-react": "^0.368.0",
    "axios": "^1.6.0",
    "@reduxjs/toolkit": "^2.0.0",
    "react-redux": "^9.0.0",
    "redux-persist": "^6.0.0",
    "react-hook-form": "^7.51.0",
    "zod": "^3.22.0",
    "@hookform/resolvers": "^3.3.0",
    "date-fns": "^3.3.0",
    "recharts": "^2.12.0"
  },
  "devDependencies": {
    "@types/node": "^20",
    "@types/react": "^18",
    "@types/react-dom": "^18",
    "autoprefixer": "^10.4.0",
    "postcss": "^8",
    "tailwindcss": "^3.4.0",
    "eslint": "^8",
    "eslint-config-next": "14.2.0"
  }
}
```

**Environment Variables:**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NEXT_PUBLIC_USER_SERVICE_URL=http://localhost:8001/api/v1
NEXT_PUBLIC_PRODUCT_SERVICE_URL=http://localhost:8002/api/v1
NEXT_PUBLIC_ORDER_SERVICE_URL=http://localhost:8003/api/v1
NEXT_PUBLIC_MINIO_URL=http://localhost:9000
```

---

## 🏛️ Domain-Driven Design (DDD) Architecture

> **Note:** Project structure trong section [Project Structure](#-project-structure) đã được tổ chức theo DDD. Section này giải thích chi tiết về DDD concepts và cách implement.

### DDD Layered Architecture

Mỗi backend service (User, Product, Order) được thiết kế theo DDD với 4 layers rõ ràng:

```
┌─────────────────────────────────────────────────────────────┐
│                    SERVICE ARCHITECTURE                      │
│                   (DDD Layered Architecture)                 │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  1. API/Interface Layer (Presentation)                      │
│     - REST endpoints (FastAPI routers)                      │
│     - Request/Response DTOs (Pydantic schemas)              │
│     - Input validation                                       │
│     - HTTP concerns                                          │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  2. Application Layer                                        │
│     - Use cases / Application services                       │
│     - Orchestration logic                                    │
│     - Transaction management                                 │
│     - DTO ↔ Domain model mapping                            │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  3. Domain Layer (Core Business Logic)                      │
│     - Entities (rich domain objects)                         │
│     - Value Objects                                          │
│     - Domain Services                                        │
│     - Domain Events                                          │
│     - Business rules & invariants                            │
│     - Repository interfaces                                  │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  4. Infrastructure Layer                                     │
│     - Repository implementations (SQLAlchemy)                │
│     - External service adapters                              │
│     - Message bus (RabbitMQ)                                 │
│     - Storage (MinIO)                                        │
│     - Database, cache, etc.                                  │
└─────────────────────────────────────────────────────────────┘
```

### DDD Core Concepts Implementation

#### 1. Domain Entity (Rich Model)

**User Entity Requirements:**

**Properties:**
- id (UUID), email (Email VO), username, password (Password VO)
- first_name, last_name, phone, role (UserRole VO)
- is_active, is_verified, created_at, updated_at
- _events (list of domain events)

**Business Methods (trong entity, KHÔNG phải service):**
1. `create()` - Factory method
   - Input: email, username, password, first_name, last_name, role
   - Logic: Validate input → Create value objects → Create entity → Emit UserRegisteredEvent
   - Output: User entity
   - Raises: ValueError nếu invalid

2. `verify_email()` 
   - Logic: Check if already verified → Set is_verified=True → Update timestamp
   - Raises: InvalidUserStateException nếu already verified

3. `deactivate()`
   - Logic: Check if already deactivated → Set is_active=False → Update timestamp
   - Raises: InvalidUserStateException nếu already deactivated

4. `update_profile(first_name, last_name, phone)`
   - Logic: Update fields if provided → Update timestamp

5. `change_password(new_password)`
   - Logic: Create Password VO → Update password → Update timestamp

6. `full_name()` - Computed property
   - Returns: "{first_name} {last_name}"

**Event Management:**
- `_add_event(event)` - Add domain event to list
- `clear_events()` - Get and clear events (sau khi publish)

#### 2. Value Objects

**Email Value Object:**
- **Properties**: value (string)
- **Immutable**: Use `@dataclass(frozen=True)`
- **Validation**: Regex pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`
- **Methods**: `is_valid()`, `__str__()`
- **Raises**: ValueError nếu invalid format

**Password Value Object:**
- **Properties**: hashed_value (string - bcrypt hash)
- **Immutable**: frozen=True
- **Methods**:
  - `create(plain_password)` - Hash password mới
  - `from_hash(hashed)` - Load từ hash có sẵn
  - `verify(plain_password)` - Verify password
  - `_validate(password)` - Validate strength
- **Validation Rules**:
  - Min 8 characters
  - At least 1 uppercase
  - At least 1 lowercase
  - At least 1 number
- **Raises**: ValueError nếu weak password

**UserRole Value Object:**
- **Type**: Enum (CUSTOMER, VENDOR, ADMIN)
- **Methods**: 
  - `is_vendor()` - Returns bool
  - `is_admin()` - Returns bool

#### 3. Repository Interface (Domain Layer)

**IUserRepository Interface - Abstract methods:**

1. `save(user: User) -> User`
   - Save hoặc update user
   - Input: User entity
   - Output: Saved user entity (with ID nếu mới tạo)

2. `find_by_id(user_id: UUID) -> Optional[User]`
   - Tìm user by ID
   - Output: User entity hoặc None

3. `find_by_email(email: Email) -> Optional[User]`
   - Tìm user by email
   - Output: User entity hoặc None

4. `find_by_username(username: str) -> Optional[User]`
   - Tìm user by username
   - Output: User entity hoặc None

5. `exists_by_email(email: Email) -> bool`
   - Check email tồn tại
   - Output: True/False

6. `exists_by_username(username: str) -> bool`
   - Check username tồn tại
   - Output: True/False

7. `delete(user_id: UUID) -> None`
   - Delete user by ID

**Note:** Interface trong Domain Layer, Implementation trong Infrastructure Layer

#### 4. Repository Implementation (Infrastructure Layer)

**UserRepositoryImpl Requirements:**

**Constructor:**
- Input: SQLAlchemy AsyncSession
- Store session for database operations

**Implement Methods:**
1. `save(user: User) -> User`
   - Logic: Check if user exists by ID → Update hoặc Create → Commit → Return entity
   - Mapping: Entity → ORM Model (use _entity_to_model())
   - Mapping: ORM Model → Entity (use _model_to_entity())

2. `find_by_id(user_id)` / `find_by_email(email)` / `find_by_username(username)`
   - Logic: Query database → Return entity hoặc None
   - Mapping: Model → Entity

3. `exists_by_email(email)` / `exists_by_username(username)`
   - Logic: Query count > 0
   - Return: bool

4. `delete(user_id)`
   - Logic: Delete by ID → Commit

**Important Methods:**
- `_entity_to_model(user: User) -> UserModel`
  - Convert domain entity → ORM model
  - Map Value Objects to primitive types (Email → str, Password → hashed_value, Role → str)

- `_model_to_entity(model: UserModel) -> User`
  - Convert ORM model → domain entity
  - Reconstruct Value Objects từ primitives

**Database Operations:**
- Use SQLAlchemy async sessions
- Use `select()` for queries
- Use `session.add()` for insert
- Use `session.commit()` để persist
- Use `session.refresh()` để get updated data

#### 5. Use Case (Application Layer)

**RegisterUserUseCase Requirements:**

**Command (Input DTO):**
```
RegisterUserCommand:
  - email: str
  - username: str
  - password: str
  - first_name: str
  - last_name: str
  - role: str (default="customer")
```

**Result (Output DTO):**
```
RegisterUserResult:
  - user_id: UUID
  - email: str
  - username: str
  - role: str
```

**Business Logic Flow:**
```
1. Validate uniqueness:
   - Check email exists → Raise UserAlreadyExistsException
   - Check username exists → Raise UserAlreadyExistsException

2. Create user (delegate to domain):
   - Call User.create() với command data
   - User entity validates và creates value objects
   - User entity emits UserRegisteredEvent

3. Persist:
   - Call repository.save(user)
   - Get user with generated ID

4. Publish domain events:
   - Get events từ user.clear_events()
   - Publish to RabbitMQ

5. Return result:
   - Map User entity → RegisterUserResult
```

**Dependencies (Inject via constructor):**
- user_repository: IUserRepository
- event_publisher: IEventPublisher (optional)

**Other Use Cases:**

**AuthenticateUserUseCase:**
- Input: username, password
- Logic: Find user → Verify password → Generate JWT tokens
- Output: access_token, refresh_token, expires_in
- Raises: InvalidCredentialsException

**UpdateProfileUseCase:**
- Input: user_id, first_name, last_name, phone
- Logic: Find user → Call user.update_profile() → Save
- Output: Updated user
- Raises: UserNotFoundException

#### 6. API Endpoint (Interface Layer)

**POST /api/v1/auth/register Endpoint:**

**Request Schema (Pydantic):**
```
RegisterRequest:
  - email: EmailStr (validated by Pydantic)
  - username: str (min_length=3, max_length=100)
  - password: str (min_length=8)
  - first_name: str
  - last_name: str
  - role: Literal["customer", "vendor"]
```

**Response Schema:**
```
RegisterResponse (201 Created):
  - id: str (UUID)
  - email: str
  - username: str
  - role: str
  - created_at: datetime

Error Response (400/409):
  - error: str
  - status_code: int
```

**Endpoint Logic Flow:**
```
1. Receive HTTP request
2. Validate request schema (Pydantic auto validation)
3. Dependency injection:
   - Get database session
   - Create UserRepositoryImpl(session)
   - Create RegisterUserUseCase(repository)
4. Map request → Command:
   - RegisterRequest → RegisterUserCommand
5. Execute use case:
   - await use_case.execute(command)
6. Handle exceptions:
   - UserAlreadyExistsException → 409 Conflict
   - ValueError → 400 Bad Request
   - Other exceptions → 500 Internal Server Error
7. Map result → Response:
   - RegisterUserResult → RegisterResponse
8. Return HTTP response
```

**Dependency Injection Pattern:**
- Inject database session via FastAPI Depends
- Create repository implementation trong endpoint
- Pass repository to use case
- Use case không biết về FastAPI hay SQLAlchemy

#### 7. Additional Value Objects (Shared)

**Money Value Object** (dùng cho Product & Order):
- **Properties**: amount (Decimal), currency (str, default="USD")
- **Immutable**: frozen=True
- **Validation**: amount >= 0
- **Methods**:
  - `add(other: Money) -> Money` - Cộng 2 Money (same currency)
  - `multiply(factor: int) -> Money` - Nhân với số nguyên
  - `__str__()` - Format: "USD 99.99"
- **Raises**: ValueError nếu negative amount hoặc different currencies

**Address Value Object** (dùng cho Order):
- **Properties**: full_name, phone, address_line1, address_line2, city, state, postal_code, country
- **Immutable**: frozen=True
- **Validation**: Required fields: full_name, phone, address_line1, city
- **Methods**: 
  - `to_dict()` - Convert to dict cho JSON serialization
- **Raises**: ValueError nếu missing required fields

**SKU Value Object** (dùng cho Product):
- **Properties**: value (str, unique identifier)
- **Validation**: Format "PROD-{category}-{number}" hoặc custom format
- **Immutable**: frozen=True

**OrderStatus Value Object** (dùng cho Order):
- **Type**: Enum (PENDING, CONFIRMED, PROCESSING, SHIPPED, DELIVERED, CANCELLED)
- **Methods**:
  - `can_transition_to(new_status)` - Validate state transitions
  - `is_final()` - Check if delivered or cancelled
- **Business Rules**:
  - PENDING → CONFIRMED/CANCELLED
  - CONFIRMED → PROCESSING/CANCELLED
  - PROCESSING → SHIPPED/CANCELLED
  - SHIPPED → DELIVERED
  - DELIVERED → Cannot change
  - CANCELLED → Cannot change

### DDD Key Patterns

#### Aggregate Root Pattern: Order Entity

**Order Entity (Aggregate Root):**

**Properties:**
- id, customer_id, order_number, status (OrderStatus VO)
- items: List[OrderItem] (aggregated entities)
- total_amount, subtotal, tax_amount, shipping_amount (Money VOs)
- payment_method, payment_status
- shipping_address, billing_address (Address VOs)
- _events (domain events)

**Business Methods:**

1. `create(customer_id, items, shipping_address, payment_method) -> Order`
   - Input: Customer ID, list of items, address, payment method
   - Logic: 
     - Validate items not empty
     - Create OrderItems từ product data
     - Calculate totals (subtotal, tax, shipping, total)
     - Set status = PENDING
     - Emit OrderCreatedEvent
   - Output: Order entity

2. `add_item(product_id, quantity, price)`
   - Logic: Check if product exists in order → Update quantity HOẶC Add new item → Recalculate total
   - Maintains invariant: total always correct

3. `remove_item(product_id)`
   - Logic: Remove item → Recalculate total
   - Validates: Cannot remove if order confirmed

4. `confirm()`
   - Logic: Check status = PENDING → Set CONFIRMED → Emit OrderConfirmedEvent
   - Validates: Can only confirm PENDING orders

5. `ship()`
   - Logic: Check status = PROCESSING → Set SHIPPED → Emit OrderShippedEvent

6. `cancel()`
   - Logic: Check can cancel → Set CANCELLED → Emit OrderCancelledEvent
   - Validates: Cannot cancel if SHIPPED or DELIVERED

7. `_recalculate_total()` - Private method
   - Logic: Sum all item totals + tax + shipping

**Aggregate Rules:**
- ✅ Order là root, OrderItem không thể tồn tại độc lập
- ✅ Mọi thay đổi OrderItems PHẢI qua Order methods
- ✅ Order đảm bảo invariants (total luôn đúng, status transitions hợp lệ)
- ✅ Transaction boundary là Order aggregate (save cả Order + Items cùng lúc)

### DDD Dependency Rule

```
┌─────────────────────────────────────────────────────────────┐
│                   DEPENDENCY DIRECTION                       │
│              (Inner layers don't depend on outer)            │
└─────────────────────────────────────────────────────────────┘

        API Layer           ────┐
            │                   │
            ↓                   │
    Application Layer       ────┤  Dependencies flow INWARD
            │                   │  (Dependency Inversion)
            ↓                   │
       Domain Layer         ────┤
         (Core)                 │
            ↑                   │
            │                   │
   Infrastructure Layer     ────┘
   (implements interfaces
    from Domain)

Rules:
✅ Domain KHÔNG depend bất kỳ layer nào (pure business logic)
✅ Application depend Domain only
✅ API depend Application + Domain (không directly depend Infrastructure)
✅ Infrastructure depend Domain (implement interfaces từ Domain)
✅ Infrastructure inject vào Application/API qua Dependency Injection
```

### DDD Testing Requirements

Chi tiết tests có trong section [Testing Strategy](#-testing-strategy).

**Summary:**
- Domain Layer: Unit tests (no mocks, no database)
- Application Layer: Unit tests (mock repositories)
- Infrastructure Layer: Integration tests (real database/services)
- API Layer: E2E tests (real HTTP requests)

### DDD Benefits cho Microservices

✅ **Separation of Concerns**: Mỗi layer có responsibility rõ ràng  
✅ **Testability**: Domain logic independent, dễ test (không cần database/mocks)  
✅ **Maintainability**: Business logic tập trung trong domain layer  
✅ **Flexibility**: Dễ thay đổi infrastructure (DB, message queue) mà không ảnh hưởng domain  
✅ **Rich Domain Model**: Business rules trong entities, không scatter trong services  
✅ **Domain Events**: Communication giữa aggregates và services (loose coupling)  
✅ **Repository Pattern**: Abstract data access, dễ thay đổi persistence  
✅ **Value Objects**: Encapsulate validation và business rules, reusable  
✅ **Aggregate Pattern**: Transaction consistency boundaries rõ ràng  
✅ **Dependency Inversion**: Core business logic không depend framework/infrastructure  

### DDD Implementation Summary

**Mỗi service có cấu trúc:**
1. **Domain Layer** (core) - Entities, Value Objects, Repository Interfaces, Events
2. **Application Layer** - Use Cases (Commands → Results), orchestration
3. **Infrastructure Layer** - Repository Implementations, adapters (DB, messaging, storage)
4. **API Layer** - FastAPI routers, DTOs (Pydantic schemas)

**Flow:**
```
HTTP Request → API Layer (validate) 
           → Application Layer (use case) 
           → Domain Layer (business logic)
           → Infrastructure Layer (persistence/messaging)
           → Response
```

---

## 🗄️ Database Schema

### Database ER Diagram (Trực quan)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          USER SERVICE DATABASE                           │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│          users               │
├──────────────────────────────┤
│ • id (PK, UUID)              │
│   email (UNIQUE)             │
│   username (UNIQUE)          │
│   password_hash              │
│   first_name                 │
│   last_name                  │
│   phone                      │
│   role (customer/vendor/admin)│
│   is_active                  │
│   is_verified                │
│   created_at                 │
│   updated_at                 │
└──────────────┬───────────────┘
               │
               │ 1:1 (if vendor)
               ▼
┌──────────────────────────────┐
│     vendor_profiles          │
├──────────────────────────────┤
│ • id (PK, UUID)              │
│   user_id (FK) → users.id    │
│   business_name              │
│   business_address           │
│   tax_id                     │
│   bank_account               │
│   is_verified                │
│   created_at                 │
│   updated_at                 │
└──────────────────────────────┘


┌─────────────────────────────────────────────────────────────────────────┐
│                        PRODUCT SERVICE DATABASE                          │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│        categories            │
├──────────────────────────────┤
│ • id (PK, UUID)              │
│   name                       │
│   slug (UNIQUE)              │
│   description                │
│   parent_id (FK) → id        │◄──┐ Self-referencing
│   created_at                 │   │ (nested categories)
│   updated_at                 │   │
└──────────────┬───────────────┘   │
               │                   │
               │                   └───
               │
               │ 1:N
               │
               ▼
┌──────────────────────────────┐
│         products             │
├──────────────────────────────┤
│ • id (PK, UUID)              │
│   vendor_id → users.id       │◄────────┐
│   category_id (FK)           │         │ Reference to
│   name                       │         │ User Service
│   slug (UNIQUE)              │         │ (via vendor_id)
│   description                │         │
│   price                      │         │
│   compare_price              │         │
│   cost_per_item              │         │
│   sku (UNIQUE)               │         │
│   barcode                    │         │
│   quantity                   │         │
│   track_quantity             │         │
│   is_active                  │         │
│   weight                     │         │
│   dimensions (JSONB)         │         │
│   created_at                 │         │
│   updated_at                 │         │
└──────────────┬───────────────┘         │
               │                         │
               │ 1:N                     │
               ▼                         │
┌──────────────────────────────┐         │
│      product_images          │         │
├──────────────────────────────┤         │
│ • id (PK, UUID)              │         │
│   product_id (FK)            │         │
│   url (MinIO)                │         │
│   alt_text                   │         │
│   position                   │         │
│   created_at                 │         │
└──────────────────────────────┘         │
                                         │
                                         │
┌─────────────────────────────────────────────────────────────────────────┐
│                         ORDER SERVICE DATABASE                           │
└─────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────┐
│          orders              │
├──────────────────────────────┤
│ • id (PK, UUID)              │
│   customer_id → users.id     │◄──────┐ Reference to
│   order_number (UNIQUE)      │       │ User Service
│   status                     │       │
│   total_amount               │       │
│   subtotal                   │       │
│   tax_amount                 │       │
│   shipping_amount            │       │
│   discount_amount            │       │
│   payment_method             │       │
│   payment_status             │       │
│   shipping_address (JSONB)   │       │
│   billing_address (JSONB)    │       │
│   notes                      │       │
│   created_at                 │       │
│   updated_at                 │       │
└──────────────┬───────────────┘       │
               │                       │
               │ 1:N                   │
               ▼                       │
┌──────────────────────────────┐       │
│       order_items            │       │
├──────────────────────────────┤       │
│ • id (PK, UUID)              │       │
│   order_id (FK)              │       │
│   product_id → products.id   │◄──┐   │ References to
│   vendor_id → users.id       │◄──┼───┘ other services
│   product_name (snapshot)    │   │
│   product_sku (snapshot)     │   │
│   quantity                   │   │
│   unit_price                 │   │
│   total_price                │   │
│   created_at                 │   │
└──────────────────────────────┘   │
                                   │
                                   └── Reference to Product Service


┌─────────────────────────────────────────────────────────────────────────┐
│                    CROSS-SERVICE RELATIONSHIPS                           │
└─────────────────────────────────────────────────────────────────────────┘

User Service ←──────┬──────────→ Product Service
    (users)         │              (vendor_id)
                    │
                    ├──────────→ Order Service
                    │              (customer_id, vendor_id)
                    │
Product Service ────┴──────────→ Order Service
   (products)                      (product_id)


Legend:
  • = Primary Key
  → = Foreign Key Reference (Cross-service or Same-service)
  ◄─ = Relationship direction
  1:N = One-to-Many
  1:1 = One-to-One
```

### User Service Database (`user_db`)

#### Table: `users`
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    phone VARCHAR(20),
    role VARCHAR(20) NOT NULL DEFAULT 'customer', -- 'customer', 'vendor', 'admin'
    is_active BOOLEAN DEFAULT TRUE,
    is_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_role ON users(role);
```

#### Table: `vendor_profiles`
```sql
CREATE TABLE vendor_profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    business_name VARCHAR(255) NOT NULL,
    business_address TEXT,
    tax_id VARCHAR(50),
    bank_account VARCHAR(50),
    is_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_vendor_profiles_user_id ON vendor_profiles(user_id);
```

---

### Product Service Database (`product_db`)

#### Table: `categories`
```sql
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    description TEXT,
    parent_id UUID REFERENCES categories(id) ON DELETE SET NULL,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_categories_slug ON categories(slug);
CREATE INDEX idx_categories_parent_id ON categories(parent_id);
```

#### Table: `products`
```sql
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    vendor_id UUID NOT NULL, -- Reference to user service
    category_id UUID REFERENCES categories(id) ON DELETE SET NULL,
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    description TEXT,
    price DECIMAL(10, 2) NOT NULL,
    compare_price DECIMAL(10, 2), -- Original price for discounts
    cost_per_item DECIMAL(10, 2),
    sku VARCHAR(100) UNIQUE,
    barcode VARCHAR(100),
    quantity INTEGER NOT NULL DEFAULT 0,
    track_quantity BOOLEAN DEFAULT TRUE,
    is_active BOOLEAN DEFAULT TRUE,
    weight DECIMAL(10, 2), -- in kg
    dimensions JSONB, -- {length, width, height}
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_products_vendor_id ON products(vendor_id);
CREATE INDEX idx_products_category_id ON products(category_id);
CREATE INDEX idx_products_slug ON products(slug);
CREATE INDEX idx_products_sku ON products(sku);
```

#### Table: `product_images`
```sql
CREATE TABLE product_images (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    url TEXT NOT NULL, -- MinIO URL
    alt_text VARCHAR(255),
    position INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_product_images_product_id ON product_images(product_id);
```

---

### Order Service Database (`order_db`)

#### Table: `orders`
```sql
CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    customer_id UUID NOT NULL, -- Reference to user service
    order_number VARCHAR(50) UNIQUE NOT NULL,
    status VARCHAR(20) DEFAULT 'pending', -- pending, confirmed, processing, shipped, delivered, cancelled
    total_amount DECIMAL(10, 2) NOT NULL,
    subtotal DECIMAL(10, 2) NOT NULL,
    tax_amount DECIMAL(10, 2) DEFAULT 0,
    shipping_amount DECIMAL(10, 2) DEFAULT 0,
    discount_amount DECIMAL(10, 2) DEFAULT 0,
    payment_method VARCHAR(50), -- cod, card, bank_transfer
    payment_status VARCHAR(20) DEFAULT 'pending', -- pending, paid, failed, refunded
    shipping_address JSONB NOT NULL,
    billing_address JSONB,
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_orders_order_number ON orders(order_number);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_orders_created_at ON orders(created_at DESC);
```

#### Table: `order_items`
```sql
CREATE TABLE order_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID REFERENCES orders(id) ON DELETE CASCADE,
    product_id UUID NOT NULL, -- Reference to product service
    vendor_id UUID NOT NULL, -- Reference to user service
    product_name VARCHAR(255) NOT NULL, -- Snapshot at order time
    product_sku VARCHAR(100),
    quantity INTEGER NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    total_price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_order_items_order_id ON order_items(order_id);
CREATE INDEX idx_order_items_product_id ON order_items(product_id);
CREATE INDEX idx_order_items_vendor_id ON order_items(vendor_id);
```

---

## 🔌 API Endpoints

### User Service (Port 8001)

#### Authentication

**POST** `/api/v1/auth/register`
```json
Request:
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe",
  "role": "customer"
}

Response (201):
{
  "id": "uuid",
  "email": "user@example.com",
  "username": "johndoe",
  "role": "customer",
  "created_at": "2024-01-01T00:00:00Z"
}
```

**POST** `/api/v1/auth/login`
```json
Request:
{
  "username": "johndoe",
  "password": "SecurePass123!"
}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

**POST** `/api/v1/auth/refresh`
```json
Request:
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIs..."
}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

**POST** `/api/v1/auth/logout`
```json
Headers:
Authorization: Bearer <token>

Response (200):
{
  "message": "Successfully logged out"
}
```

#### User Management

**GET** `/api/v1/users/me`
```json
Headers:
Authorization: Bearer <token>

Response (200):
{
  "id": "uuid",
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Doe",
  "role": "customer",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00Z"
}
```

**PUT** `/api/v1/users/me`
```json
Headers:
Authorization: Bearer <token>

Request:
{
  "first_name": "John",
  "last_name": "Smith",
  "phone": "+1234567890"
}

Response (200):
{
  "id": "uuid",
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Smith",
  "phone": "+1234567890",
  "role": "customer"
}
```

**GET** `/api/v1/users/{user_id}` (Admin only)

---

### Product Service (Port 8002)

#### Products

**GET** `/api/v1/products`
```json
Query Params:
- page: int = 1
- limit: int = 20
- category_id: uuid (optional)
- vendor_id: uuid (optional)
- search: string (optional)
- min_price: float (optional)
- max_price: float (optional)
- sort_by: string = "created_at" (created_at, price, name)
- order: string = "desc" (asc, desc)

Response (200):
{
  "items": [
    {
      "id": "uuid",
      "name": "Product Name",
      "slug": "product-name",
      "description": "Product description",
      "price": 99.99,
      "compare_price": 129.99,
      "sku": "PROD-001",
      "quantity": 100,
      "is_active": true,
      "category": {
        "id": "uuid",
        "name": "Electronics"
      },
      "images": [
        {
          "url": "http://minio:9000/products/image1.jpg",
          "alt_text": "Product image"
        }
      ],
      "vendor_id": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "total": 100,
  "page": 1,
  "limit": 20,
  "pages": 5
}
```

**GET** `/api/v1/products/{product_id}`
```json
Response (200):
{
  "id": "uuid",
  "name": "Product Name",
  "slug": "product-name",
  "description": "Detailed product description...",
  "price": 99.99,
  "compare_price": 129.99,
  "sku": "PROD-001",
  "quantity": 100,
  "weight": 0.5,
  "dimensions": {
    "length": 10,
    "width": 5,
    "height": 3
  },
  "category": {
    "id": "uuid",
    "name": "Electronics",
    "slug": "electronics"
  },
  "images": [...],
  "vendor_id": "uuid",
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

**POST** `/api/v1/products` (Vendor only)
```json
Headers:
Authorization: Bearer <token>
Content-Type: multipart/form-data

Request:
{
  "name": "New Product",
  "description": "Product description",
  "price": 99.99,
  "category_id": "uuid",
  "quantity": 50,
  "sku": "PROD-002",
  "images": [File, File] // Multipart files
}

Response (201):
{
  "id": "uuid",
  "name": "New Product",
  "slug": "new-product",
  "price": 99.99,
  "images": [
    {
      "url": "http://minio:9000/products/abc123.jpg",
      "alt_text": "Product image"
    }
  ],
  "created_at": "2024-01-01T00:00:00Z"
}
```

**PUT** `/api/v1/products/{product_id}` (Vendor only, own products)

**DELETE** `/api/v1/products/{product_id}` (Vendor only, own products)

#### Categories

**GET** `/api/v1/categories`
```json
Response (200):
[
  {
    "id": "uuid",
    "name": "Electronics",
    "slug": "electronics",
    "description": "Electronic devices",
    "parent_id": null,
    "children": [
      {
        "id": "uuid",
        "name": "Phones",
        "slug": "phones"
      }
    ]
  }
]
```

**POST** `/api/v1/categories` (Admin only)

**PUT** `/api/v1/categories/{category_id}` (Admin only)

**DELETE** `/api/v1/categories/{category_id}` (Admin only)

---

### Order Service (Port 8003)

#### Orders

**POST** `/api/v1/orders`
```json
Headers:
Authorization: Bearer <token>

Request:
{
  "items": [
    {
      "product_id": "uuid",
      "quantity": 2
    },
    {
      "product_id": "uuid2",
      "quantity": 1
    }
  ],
  "shipping_address": {
    "full_name": "John Doe",
    "phone": "+1234567890",
    "address_line1": "123 Main St",
    "address_line2": "Apt 4B",
    "city": "New York",
    "state": "NY",
    "postal_code": "10001",
    "country": "US"
  },
  "payment_method": "cod",
  "notes": "Please deliver in the morning"
}

Response (201):
{
  "id": "uuid",
  "order_number": "ORD-20240101-001",
  "status": "pending",
  "subtotal": 199.98,
  "tax_amount": 15.99,
  "shipping_amount": 10.00,
  "total_amount": 225.97,
  "payment_method": "cod",
  "payment_status": "pending",
  "items": [
    {
      "product_id": "uuid",
      "product_name": "Product 1",
      "quantity": 2,
      "unit_price": 99.99,
      "total_price": 199.98
    }
  ],
  "shipping_address": {...},
  "created_at": "2024-01-01T00:00:00Z"
}
```

**GET** `/api/v1/orders`
```json
Headers:
Authorization: Bearer <token>

Query Params:
- page: int = 1
- limit: int = 20
- status: string (optional)

Response (200):
{
  "items": [...],
  "total": 50,
  "page": 1,
  "limit": 20,
  "pages": 3
}
```

**GET** `/api/v1/orders/{order_id}`
```json
Headers:
Authorization: Bearer <token>

Response (200):
{
  "id": "uuid",
  "order_number": "ORD-20240101-001",
  "status": "confirmed",
  "total_amount": 225.97,
  "items": [...],
  "shipping_address": {...},
  "created_at": "2024-01-01T00:00:00Z"
}
```

**PATCH** `/api/v1/orders/{order_id}/status`
```json
Headers:
Authorization: Bearer <token>

Request:
{
  "status": "shipped"
}

Response (200):
{
  "id": "uuid",
  "order_number": "ORD-20240101-001",
  "status": "shipped",
  "updated_at": "2024-01-01T12:00:00Z"
}
```

**GET** `/api/v1/orders/vendor/me` (Vendor only - get orders containing their products)

---

### Health & Metrics (All Services)

**GET** `/health`
```json
Response (200):
{
  "status": "healthy",
  "service": "user-service",
  "version": "1.0.0",
  "timestamp": "2024-01-01T00:00:00Z",
  "checks": {
    "database": "ok",
    "redis": "ok",
    "rabbitmq": "ok"
  }
}
```

**GET** `/metrics` (Prometheus format)
```
# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total{method="GET",endpoint="/api/v1/products",status="200"} 1234
```

---

## 🎨 Frontend Implementation (Next.js + Shadcn/UI)

### Configuration Files

#### tailwind.config.ts
```typescript
import type { Config } from "tailwindcss"

const config = {
  darkMode: ["class"],
  content: [
    './pages/**/*.{ts,tsx}',
    './components/**/*.{ts,tsx}',
    './app/**/*.{ts,tsx}',
    './src/**/*.{ts,tsx}',
  ],
  prefix: "",
  theme: {
    container: {
      center: true,
      padding: "2rem",
      screens: {
        "2xl": "1400px",
      },
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
      keyframes: {
        "accordion-down": {
          from: { height: "0" },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: "0" },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.2s ease-out",
        "accordion-up": "accordion-up 0.2s ease-out",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
} satisfies Config

export default config
```

#### next.config.js
```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    remotePatterns: [
      {
        protocol: 'http',
        hostname: 'localhost',
        port: '9000',
        pathname: '/products/**',
      },
      {
        protocol: 'http',
        hostname: 'minio',
        port: '9000',
        pathname: '/**',
      },
    ],
  },
  async rewrites() {
    return [
      {
        source: '/api/auth/:path*',
        destination: `${process.env.NEXT_PUBLIC_USER_SERVICE_URL}/auth/:path*`,
      },
      {
        source: '/api/products/:path*',
        destination: `${process.env.NEXT_PUBLIC_PRODUCT_SERVICE_URL}/products/:path*`,
      },
      {
        source: '/api/orders/:path*',
        destination: `${process.env.NEXT_PUBLIC_ORDER_SERVICE_URL}/orders/:path*`,
      },
    ]
  },
}

module.exports = nextConfig
```

### API Client Implementation

#### lib/api/client.ts Requirements

**ApiClient Class:**
- **Setup**: Axios instance với baseURL từ env
- **Timeout**: 10000ms
- **Default headers**: Content-Type: application/json

**Request Interceptor:**
- Logic: Get token từ Redux store → Add to Authorization header
- Format: `Bearer {token}`

**Response Interceptor:**
- Logic: Handle 401 errors
  - Get refresh_token từ store
  - Call /auth/refresh endpoint
  - Update access_token in store
  - Retry original request
  - If refresh fails → Logout → Redirect to /login

#### lib/api/auth.ts Requirements

**TypeScript Interfaces:**
```typescript
LoginRequest { username, password }
RegisterRequest { email, username, password, first_name, last_name, role }
AuthResponse { access_token, refresh_token, token_type, expires_in }
User { id, email, username, first_name, last_name, role, is_active, created_at }
```

**API Methods:**
- `login(data)` → POST /auth/login → AuthResponse
- `register(data)` → POST /auth/register → User
- `logout()` → POST /auth/logout → void
- `getCurrentUser()` → GET /users/me → User
- `refreshToken(token)` → POST /auth/refresh → AuthResponse

#### lib/api/products.ts Requirements

**TypeScript Interfaces:**
```typescript
Product { id, name, slug, description, price, compare_price, sku, quantity, category, images, vendor_id }
ProductsResponse { items: Product[], total, page, limit, pages }
ProductFilters { page, limit, category_id, vendor_id, search, min_price, max_price, sort_by, order }
```

**API Methods:**
- `getProducts(filters?)` → GET /products?{filters} → ProductsResponse
- `getProduct(id)` → GET /products/{id} → Product
- `createProduct(formData)` → POST /products → Product (multipart/form-data)
- `updateProduct(id, formData)` → PUT /products/{id} → Product
- `deleteProduct(id)` → DELETE /products/{id} → void

**Similar cho lib/api/orders.ts**

### State Management với Redux Toolkit

#### store/index.ts Requirements

**Store Configuration:**
- Use `configureStore` từ Redux Toolkit
- **Slices**: auth, cart (có thể thêm products, orders)
- **Middleware**: Default middleware + Redux Persist
- **TypeScript**: Export RootState, AppDispatch types
- **Typed Hooks**: Export useAppDispatch, useAppSelector

**Redux Persist:**
- Persist auth slice: token, refreshToken, user
- Persist cart slice: items
- Storage: localStorage

#### store/slices/authSlice.ts Requirements

**State:**
```typescript
AuthState {
  user: User | null
  token: string | null
  refreshToken: string | null
  isAuthenticated: boolean
  isLoading: boolean
  error: string | null
}
```

**Async Thunks (API Calls):**
1. `login({ username, password })`
   - Call authApi.login()
   - Return AuthResponse
   - Errors handled by Redux Toolkit

2. `fetchCurrentUser()`
   - Call authApi.getCurrentUser()
   - Return User
   - Set user in state

3. `logout()`
   - Call authApi.logout()
   - Clear state

**Reducers:**
- `setToken(token)` - Manually set token
- `setRefreshToken(token)` - Manually set refresh token
- `clearAuth()` - Clear all auth state

**Extra Reducers (Handle async thunks):**
- login.pending → Set isLoading=true, error=null
- login.fulfilled → Set token, refreshToken, isAuthenticated=true
- login.rejected → Set error, isAuthenticated=false
- fetchCurrentUser.fulfilled → Set user
- logout.fulfilled → Clear all state

**Selectors (Export):**
- `selectAuth` - Whole auth state
- `selectIsAuthenticated` - Boolean
- `selectUser` - User object
- `selectToken` - Token string

#### store/slices/authSlice.ts Requirements

**State:**
```
- user: User | null
- token, refreshToken: string | null
- isAuthenticated, isLoading: boolean
- error: string | null
```

**Async Thunks:**
- `login({ username, password })` → Call authApi.login()
- `fetchCurrentUser()` → Call authApi.getCurrentUser()
- `logout()` → Call authApi.logout()

**Reducers:**
- `setToken(token)`, `setRefreshToken(token)`, `clearAuth()`

**Extra Reducers:**
- Handle pending/fulfilled/rejected cho từng thunk
- Update isLoading, error states appropriately

**Selectors:** selectAuth, selectIsAuthenticated, selectUser, selectToken

#### store/slices/cartSlice.ts Requirements

**State:**
```
CartItem { product_id, name, price, quantity, image? }
CartState { items: CartItem[] }
```

**Reducers:**
1. `addItem(item: CartItem)`
   - Logic: Check if exists → Increase quantity HOẶC Add new item

2. `removeItem(productId: string)`
   - Logic: Filter out item

3. `updateQuantity({ productId, quantity })`
   - Logic: Update quantity HOẶC remove if quantity <= 0

4. `clearCart()`
   - Logic: Empty items array

**Selectors:**
- `selectCartItems` - Array of items
- `selectCartTotalPrice` - Sum of (price * quantity)
- `selectCartTotalItems` - Sum of quantities

#### app/providers.tsx Requirements

**Redux Provider Setup:**
- Wrap app với `<Provider store={store}>`
- Wrap với `<PersistGate persistor={persistor}>` nếu dùng Redux Persist
- Export Providers component
- Import trong app/layout.tsx

---

### Component Requirements

#### components/auth/login-form.tsx

**Responsibilities:**
- Display login form (username, password fields)
- Validate input với Zod schema
- Dispatch login action (Redux)
- Handle success/error states
- Redirect to dashboard on success

**Logic Flow:**
1. User nhập username, password
2. Validate với React Hook Form + Zod (min 3 chars username, min 8 chars password)
3. On submit → dispatch(login({ username, password }))
4. Handle responses:
   - Success → dispatch(fetchCurrentUser()) → Show toast → Redirect to /dashboard
   - Error → Show error toast
5. Disable form during loading

**UI Elements:**
- Username Input (Shadcn Input)
- Password Input (type="password")
- Submit Button (shows "Logging in..." during loading)
- Error messages (text-destructive)

**Redux Integration:**
- useAppDispatch, useAppSelector
- Select isLoading từ authSlice
- Dispatch login, fetchCurrentUser thunks

#### components/products/product-card.tsx

**Responsibilities:**
- Display product info (image, name, price, description)
- Show discount badge if có compare_price
- Add to cart button
- Link to product detail page

**UI Elements:**
- Card component (Shadcn Card)
- Image (Next.js Image component, aspect-square)
- Product name (link to /products/{slug})
- Price (large font)
- Compare price (strikethrough nếu có)
- Discount badge (calculate % off)
- Add to Cart button (Shadcn Button)

**Logic:**
- handleAddToCart → dispatch(addItem({ product_id, name, price, quantity: 1, image }))
- Show toast notification "Added to cart"

**Redux Integration:**
- useAppDispatch
- Dispatch addItem action từ cartSlice

### Frontend Dockerfile

```dockerfile
# apps/web/Dockerfile
FROM node:20-alpine AS base

# Dependencies
FROM base AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app

COPY package.json package-lock.json* ./
RUN npm ci

# Builder
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

ENV NEXT_TELEMETRY_DISABLED 1

RUN npm run build

# Runner
FROM base AS runner
WORKDIR /app

ENV NODE_ENV production
ENV NEXT_TELEMETRY_DISABLED 1

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3000

ENV PORT 3000
ENV HOSTNAME "0.0.0.0"

CMD ["node", "server.js"]
```

---

## 📨 Event-Driven Communication

### RabbitMQ Events

#### Exchange Configuration
```python
# Use topic exchange for flexible routing
EXCHANGE_NAME = "ecommerce.events"
EXCHANGE_TYPE = "topic"
```

#### Event Schema (Base)
```python
{
  "event_id": "uuid",
  "event_type": "order.created",
  "timestamp": "2024-01-01T00:00:00Z",
  "service": "order-service",
  "data": {...}
}
```

#### Events List

1. **User Events**
   - `user.registered` - Routing key: `user.registered`
   - `user.verified` - Routing key: `user.verified`
   - `vendor.approved` - Routing key: `vendor.approved`

2. **Product Events**
   - `product.created` - Routing key: `product.created`
   - `product.updated` - Routing key: `product.updated`
   - `product.deleted` - Routing key: `product.deleted`
   - `product.out_of_stock` - Routing key: `product.stock.out`

3. **Order Events**
   - `order.created` - Routing key: `order.created`
   - `order.confirmed` - Routing key: `order.confirmed`
   - `order.shipped` - Routing key: `order.shipped`
   - `order.delivered` - Routing key: `order.delivered`
   - `order.cancelled` - Routing key: `order.cancelled`

4. **Payment Events**
   - `payment.completed` - Routing key: `payment.completed`
   - `payment.failed` - Routing key: `payment.failed`
   - `payment.refunded` - Routing key: `payment.refunded`

#### Example: Order Created Event
```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440000",
  "event_type": "order.created",
  "timestamp": "2024-01-01T10:30:00Z",
  "service": "order-service",
  "data": {
    "order_id": "uuid",
    "order_number": "ORD-20240101-001",
    "customer_id": "uuid",
    "customer_email": "customer@example.com",
    "total_amount": 225.97,
    "items": [
      {
        "product_id": "uuid",
        "product_name": "Product 1",
        "vendor_id": "uuid",
        "quantity": 2,
        "price": 99.99
      }
    ]
  }
}
```

#### Implementation Example (Publisher)
```python
# services/order-service/app/events/publisher.py
import json
import pika
from app.config import settings

class EventPublisher:
    def __init__(self):
        self.connection = pika.BlockingConnection(
            pika.URLParameters(settings.RABBITMQ_URL)
        )
        self.channel = self.connection.channel()
        self.channel.exchange_declare(
            exchange="ecommerce.events",
            exchange_type="topic",
            durable=True
        )
    
    def publish(self, routing_key: str, event: dict):
        self.channel.basic_publish(
            exchange="ecommerce.events",
            routing_key=routing_key,
            body=json.dumps(event),
            properties=pika.BasicProperties(
                delivery_mode=2,  # persistent
                content_type="application/json"
            )
        )
```

#### Implementation Example (Consumer)
```python
# services/notification-service/app/events/consumer.py
import json
import pika
from app.config import settings
from app.events.handlers import handle_order_created

class EventConsumer:
    def __init__(self):
        self.connection = pika.BlockingConnection(
            pika.URLParameters(settings.RABBITMQ_URL)
        )
        self.channel = self.connection.channel()
        self.channel.exchange_declare(
            exchange="ecommerce.events",
            exchange_type="topic",
            durable=True
        )
        
        # Declare queue
        queue = self.channel.queue_declare(
            queue="notification.queue",
            durable=True
        )
        
        # Bind to routing keys
        self.channel.queue_bind(
            exchange="ecommerce.events",
            queue="notification.queue",
            routing_key="order.*"
        )
        self.channel.queue_bind(
            exchange="ecommerce.events",
            queue="notification.queue",
            routing_key="payment.*"
        )
    
    def start_consuming(self):
        self.channel.basic_consume(
            queue="notification.queue",
            on_message_callback=self.on_message,
            auto_ack=False
        )
        print("Started consuming events...")
        self.channel.start_consuming()
    
    def on_message(self, ch, method, properties, body):
        try:
            event = json.loads(body)
            routing_key = method.routing_key
            
            if routing_key == "order.created":
                handle_order_created(event)
            # ... handle other events
            
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as e:
            print(f"Error processing event: {e}")
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)
```

---

## 🔐 Authentication & Authorization

### JWT Token Structure

**Access Token Payload:**
```json
{
  "sub": "user-uuid",
  "username": "johndoe",
  "email": "user@example.com",
  "role": "customer",
  "type": "access",
  "exp": 1704110400,
  "iat": 1704108600
}
```

**Refresh Token Payload:**
```json
{
  "sub": "user-uuid",
  "type": "refresh",
  "exp": 1704713400,
  "iat": 1704108600
}
```

### JWT Utility Implementation
```python
# services/user-service/app/utils/jwt.py
from datetime import datetime, timedelta
import jwt
from app.config import settings

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode.update({"exp": expire, "type": "access"})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    return encoded_jwt

def decode_token(token: str):
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired")
    except jwt.JWTError:
        raise Exception("Invalid token")
```

### Authentication Dependency
```python
# services/user-service/app/dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.utils.jwt import decode_token
from app.services.user_service import UserService

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    user_service: UserService = Depends()
):
    token = credentials.credentials
    try:
        payload = decode_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials"
            )
        user = await user_service.get_user_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )
        return user
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )

async def require_role(required_role: str):
    def role_checker(current_user = Depends(get_current_user)):
        if current_user.role != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    return role_checker
```

### Role-Based Access Control (RBAC)

**Roles:**
- `customer`: Can browse products, place orders, view own orders
- `vendor`: Can manage own products, view orders containing their products
- `admin`: Full access to all resources

**Usage in Endpoints:**
```python
from fastapi import APIRouter, Depends
from app.dependencies import get_current_user, require_role

router = APIRouter()

# Customer or higher
@router.get("/orders/me")
async def get_my_orders(current_user = Depends(get_current_user)):
    pass

# Vendor only
@router.post("/products")
async def create_product(current_user = Depends(require_role("vendor"))):
    pass

# Admin only
@router.delete("/users/{user_id}")
async def delete_user(current_user = Depends(require_role("admin"))):
    pass
```

---

## 📦 File Storage (MinIO)

### MinIO Configuration

**Bucket Structure:**
- `products` - Product images
- `avatars` - User profile pictures
- `documents` - Vendor documents (tax ID, business license)

### Storage Service Implementation
```python
# services/product-service/app/services/storage_service.py
from minio import Minio
from minio.error import S3Error
from app.config import settings
import uuid
from pathlib import Path

class StorageService:
    def __init__(self):
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE
        )
        self._ensure_bucket_exists()
    
    def _ensure_bucket_exists(self):
        if not self.client.bucket_exists(settings.MINIO_BUCKET_NAME):
            self.client.make_bucket(settings.MINIO_BUCKET_NAME)
    
    async def upload_file(self, file, folder: str = ""):
        try:
            # Generate unique filename
            file_ext = Path(file.filename).suffix
            unique_filename = f"{uuid.uuid4()}{file_ext}"
            object_name = f"{folder}/{unique_filename}" if folder else unique_filename
            
            # Upload to MinIO
            self.client.put_object(
                bucket_name=settings.MINIO_BUCKET_NAME,
                object_name=object_name,
                data=file.file,
                length=-1,  # Unknown size
                part_size=10*1024*1024,  # 10MB parts
                content_type=file.content_type
            )
            
            # Return public URL
            url = f"http://{settings.MINIO_ENDPOINT}/{settings.MINIO_BUCKET_NAME}/{object_name}"
            return url
        except S3Error as e:
            raise Exception(f"Failed to upload file: {str(e)}")
    
    async def delete_file(self, url: str):
        try:
            # Extract object name from URL
            object_name = url.split(f"{settings.MINIO_BUCKET_NAME}/")[1]
            self.client.remove_object(
                bucket_name=settings.MINIO_BUCKET_NAME,
                object_name=object_name
            )
        except S3Error as e:
            raise Exception(f"Failed to delete file: {str(e)}")
```

### Upload Endpoint Example
```python
from fastapi import APIRouter, File, UploadFile, Depends
from app.services.storage_service import StorageService

router = APIRouter()

@router.post("/products/{product_id}/images")
async def upload_product_image(
    product_id: str,
    file: UploadFile = File(...),
    storage_service: StorageService = Depends()
):
    # Validate file type
    if file.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(400, "Invalid file type")
    
    # Upload to MinIO
    url = await storage_service.upload_file(file, folder="products")
    
    # Save URL to database
    # ...
    
    return {"url": url}
```

---

## 📊 Monitoring & Logging

### Prometheus Metrics

**Metrics to Track:**
- HTTP request count by endpoint, method, status code
- HTTP request duration (histogram)
- Active requests (gauge)
- Database connection pool size
- RabbitMQ message publish/consume count
- Cache hit/miss ratio

**Implementation:**
```python
# shared/middleware.py
from prometheus_client import Counter, Histogram, Gauge
import time

# Metrics
http_requests_total = Counter(
    'http_requests_total',
    'Total HTTP requests',
    ['method', 'endpoint', 'status']
)

http_request_duration_seconds = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint']
)

active_requests = Gauge(
    'active_requests',
    'Number of active requests',
    ['method', 'endpoint']
)

# Middleware
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

class PrometheusMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        method = request.method
        endpoint = request.url.path
        
        active_requests.labels(method=method, endpoint=endpoint).inc()
        start_time = time.time()
        
        response = await call_next(request)
        
        duration = time.time() - start_time
        http_request_duration_seconds.labels(
            method=method,
            endpoint=endpoint
        ).observe(duration)
        
        http_requests_total.labels(
            method=method,
            endpoint=endpoint,
            status=response.status_code
        ).inc()
        
        active_requests.labels(method=method, endpoint=endpoint).dec()
        
        return response
```

**Metrics Endpoint:**
```python
# In main.py
from prometheus_client import make_asgi_app

metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)
```

### Logging Configuration

**JSON Logging:**
```python
# services/user-service/app/config.py
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "service": "user-service",
            "message": record.getMessage(),
            "logger": record.name,
            "path": record.pathname,
            "line": record.lineno
        }
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_data)

def setup_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())
    
    logger = logging.getLogger()
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    
    return logger
```

### Grafana Dashboards

**Dashboard 1: Service Health**
- Service uptime
- Request rate (requests/sec)
- Error rate (%)
- Response time (p50, p95, p99)
- Active connections

**Dashboard 2: Business Metrics**
- Orders created per hour
- Revenue per hour
- Product views
- User registrations
- Conversion rate

---

## 🐳 Docker Configuration

### Nginx Configuration

#### infra/docker/nginx/nginx.conf
```nginx
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;

    log_format main '$remote_addr - $remote_user [$time_local] "$request" '
                    '$status $body_bytes_sent "$http_referer" '
                    '"$http_user_agent" "$http_x_forwarded_for"';

    access_log /var/log/nginx/access.log main;

    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;

    gzip on;
    gzip_disable "msie6";
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript 
               application/json application/javascript application/xml+rss;

    include /etc/nginx/conf.d/*.conf;
}
```

#### infra/docker/nginx/default.conf
```nginx
upstream frontend {
    server frontend:3000;
}

upstream user_service {
    server user-service:8001;
}

upstream product_service {
    server product-service:8002;
}

upstream order_service {
    server order-service:8003;
}

# Rate limiting
limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
limit_req_zone $binary_remote_addr zone=auth_limit:10m rate=5r/m;

server {
    listen 80;
    server_name localhost;

    client_max_body_size 10M;

    # Frontend
    location / {
        proxy_pass http://frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # API Gateway - User Service
    location /api/v1/auth {
        limit_req zone=auth_limit burst=5 nodelay;
        proxy_pass http://user_service/api/v1/auth;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/v1/users {
        limit_req zone=api_limit burst=20 nodelay;
        proxy_pass http://user_service/api/v1/users;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # API Gateway - Product Service
    location /api/v1/products {
        limit_req zone=api_limit burst=20 nodelay;
        proxy_pass http://product_service/api/v1/products;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api/v1/categories {
        limit_req zone=api_limit burst=20 nodelay;
        proxy_pass http://product_service/api/v1/categories;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # API Gateway - Order Service
    location /api/v1/orders {
        limit_req zone=api_limit burst=20 nodelay;
        proxy_pass http://order_service/api/v1/orders;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Health checks
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }
}
```

### Root docker-compose.yml
```yaml
version: '3.8'

services:
  # Layer 1: Reverse Proxy (Nginx)
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./infra/docker/nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./infra/docker/nginx/default.conf:/etc/nginx/conf.d/default.conf
    depends_on:
      - api-gateway
      - frontend
    networks:
      - ecommerce-network
    restart: unless-stopped

  # Layer 2: API Gateway Service (FastAPI)
  api-gateway:
    build:
      context: ./infra/gateway
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      JWT_SECRET_KEY: ${JWT_SECRET_KEY:-dev-secret-key-change-in-production}
      JWT_ALGORITHM: HS256
      USER_SERVICE_URL: http://user-service:8001
      PRODUCT_SERVICE_URL: http://product-service:8002
      ORDER_SERVICE_URL: http://order-service:8003
      CIRCUIT_BREAKER_THRESHOLD: 5
      CIRCUIT_BREAKER_TIMEOUT: 30
      MAX_RETRIES: 3
      RETRY_BACKOFF: 1.0
      CORS_ORIGINS: '["http://localhost:3000", "http://localhost"]'
    depends_on:
      user-service:
        condition: service_healthy
      product-service:
        condition: service_healthy
      order-service:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    networks:
      - ecommerce-network
    restart: unless-stopped

  # Frontend
  frontend:
    build:
      context: ./apps/web
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      NEXT_PUBLIC_API_URL: http://localhost/api/v1  # Via Nginx → API Gateway → Services
      NEXT_PUBLIC_MINIO_URL: http://localhost:9000
    networks:
      - ecommerce-network
    restart: unless-stopped

  # Databases
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init-db.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  rabbitmq:
    image: rabbitmq:3.12-management-alpine
    environment:
      RABBITMQ_DEFAULT_USER: guest
      RABBITMQ_DEFAULT_PASS: guest
    ports:
      - "5672:5672"
      - "15672:15672"  # Management UI
    healthcheck:
      test: ["CMD", "rabbitmq-diagnostics", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  minio:
    image: minio/minio:latest
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin
    ports:
      - "9000:9000"
      - "9001:9001"  # Console UI
    volumes:
      - minio_data:/data
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Services
  user-service:
    build:
      context: ./services/user-service
      dockerfile: Dockerfile
    ports:
      - "8001:8001"
    environment:
      DATABASE_URL: postgresql://postgres:postgres@postgres:5432/user_db
      REDIS_URL: redis://redis:6379/0
      RABBITMQ_URL: amqp://guest:guest@rabbitmq:5672/
      JWT_SECRET_KEY: ${JWT_SECRET_KEY:-dev-secret-key-change-in-production}
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      rabbitmq:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8001/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  product-service:
    build:
      context: ./services/product-service
      dockerfile: Dockerfile
    ports:
      - "8002:8002"
    environment:
      DATABASE_URL: postgresql://postgres:postgres@postgres:5432/product_db
      REDIS_URL: redis://redis:6379/1
      RABBITMQ_URL: amqp://guest:guest@rabbitmq:5672/
      MINIO_ENDPOINT: minio:9000
      MINIO_ACCESS_KEY: minioadmin
      MINIO_SECRET_KEY: minioadmin
      MINIO_BUCKET_NAME: products
      MINIO_SECURE: "false"
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      rabbitmq:
        condition: service_healthy
      minio:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8002/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  order-service:
    build:
      context: ./services/order-service
      dockerfile: Dockerfile
    ports:
      - "8003:8003"
    environment:
      DATABASE_URL: postgresql://postgres:postgres@postgres:5432/order_db
      REDIS_URL: redis://redis:6379/2
      RABBITMQ_URL: amqp://guest:guest@rabbitmq:5672/
      USER_SERVICE_URL: http://user-service:8001
      PRODUCT_SERVICE_URL: http://product-service:8002
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      rabbitmq:
        condition: service_healthy
      user-service:
        condition: service_healthy
      product-service:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8003/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  notification-service:
    build:
      context: ./services/notification-service
      dockerfile: Dockerfile
    ports:
      - "8004:8004"
    environment:
      RABBITMQ_URL: amqp://guest:guest@rabbitmq:5672/
      SMTP_HOST: ${SMTP_HOST:-smtp.gmail.com}
      SMTP_PORT: ${SMTP_PORT:-587}
      SMTP_USER: ${SMTP_USER}
      SMTP_PASSWORD: ${SMTP_PASSWORD}
      SMTP_FROM: ${SMTP_FROM:-noreply@ecommerce.com}
    depends_on:
      rabbitmq:
        condition: service_healthy

  # Monitoring
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      GF_SECURITY_ADMIN_USER: admin
      GF_SECURITY_ADMIN_PASSWORD: admin
    volumes:
      - grafana_data:/var/lib/grafana
      - ./grafana/dashboards:/etc/grafana/provisioning/dashboards
      - ./grafana/datasources:/etc/grafana/provisioning/datasources
    depends_on:
      - prometheus

volumes:
  postgres_data:
  minio_data:
  prometheus_data:
  grafana_data:

networks:
  default:
    name: ecommerce-network
```

### init-db.sql
```sql
-- Create databases for each service
CREATE DATABASE user_db;
CREATE DATABASE product_db;
CREATE DATABASE order_db;
```

### prometheus.yml
```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'user-service'
    static_configs:
      - targets: ['user-service:8001']
    metrics_path: '/metrics'

  - job_name: 'product-service'
    static_configs:
      - targets: ['product-service:8002']
    metrics_path: '/metrics'

  - job_name: 'order-service'
    static_configs:
      - targets: ['order-service:8003']
    metrics_path: '/metrics'

  - job_name: 'notification-service'
    static_configs:
      - targets: ['notification-service:8004']
    metrics_path: '/metrics'
```

### Service Dockerfile Template
```dockerfile
# services/user-service/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install uv
RUN pip install uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv pip install --system -r pyproject.toml

# Copy application code
COPY ./app ./app

# Expose port
EXPOSE 8001

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
```

### pyproject.toml Template
```toml
[project]
name = "user-service"
version = "1.0.0"
description = "User Service for E-commerce"
requires-python = ">=3.11"
dependencies = [
    "fastapi>=0.100.0",
    "uvicorn[standard]>=0.23.0",
    "sqlalchemy>=2.0.0",
    "asyncpg>=0.28.0",
    "pydantic>=2.0.0",
    "pydantic-settings>=2.0.0",
    "pyjwt>=2.8.0",
    "bcrypt>=4.0.0",
    "redis>=5.0.0",
    "pika>=1.3.0",
    "prometheus-client>=0.17.0",
    "python-multipart>=0.0.6",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-asyncio>=0.21.0",
    "httpx>=0.24.0",
    "pytest-cov>=4.1.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

---

## 💻 Development Workflow

### Makefile
```makefile
.PHONY: help install install-frontend dev-setup infra-up infra-down up down logs clean test migrate seed

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m # No Color

help:
	@echo "$(BLUE)E-commerce Microservices - Available Commands$(NC)"
	@echo ""
	@echo "$(GREEN)Setup & Installation:$(NC)"
	@echo "  make install           - Install all backend dependencies (uv)"
	@echo "  make install-frontend  - Install frontend dependencies (npm)"
	@echo "  make dev-setup         - Setup development environment"
	@echo ""
	@echo "$(GREEN)Infrastructure (Docker):$(NC)"
	@echo "  make infra-up          - Start infrastructure only (postgres, redis, rabbitmq, minio)"
	@echo "  make infra-down        - Stop infrastructure"
	@echo "  make up                - Start all services with Docker Compose"
	@echo "  make down              - Stop all services"
	@echo "  make logs              - View all logs"
	@echo ""
	@echo "$(GREEN)Development (Process Mode):$(NC)"
	@echo "  make dev-user          - Run user service locally (port 8001)"
	@echo "  make dev-product       - Run product service locally (port 8002)"
	@echo "  make dev-order         - Run order service locally (port 8003)"
	@echo "  make dev-notification  - Run notification service locally (port 8004)"
	@echo "  make dev-gateway       - Run API gateway service locally (port 8000)"
	@echo "  make dev-frontend      - Run frontend locally (port 3000)"
	@echo "  make dev-all           - Run all services in process mode (use tmux/screen)"
	@echo ""
	@echo "$(GREEN)Database:$(NC)"
	@echo "  make migrate           - Run all database migrations"
	@echo "  make migrate-user      - Run user service migrations"
	@echo "  make migrate-product   - Run product service migrations"
	@echo "  make migrate-order     - Run order service migrations"
	@echo "  make seed              - Seed database with test data"
	@echo "  make db-reset          - Reset all databases (WARNING: Deletes all data)"
	@echo ""
	@echo "$(GREEN)Testing:$(NC)"
	@echo "  make test              - Run all tests"
	@echo "  make test-user         - Run user service tests"
	@echo "  make test-product      - Run product service tests"
	@echo "  make test-order        - Run order service tests"
	@echo "  make test-frontend     - Run frontend tests"
	@echo ""
	@echo "$(GREEN)Utilities:$(NC)"
	@echo "  make clean             - Clean up containers, volumes, and cache"
	@echo "  make clean-frontend    - Clean frontend node_modules and .next"
	@echo "  make logs-user         - View user service logs"
	@echo "  make logs-product      - View product service logs"
	@echo "  make logs-order        - View order service logs"
	@echo "  make logs-gateway      - View API gateway logs"
	@echo "  make logs-frontend     - View frontend logs"
	@echo ""

# ============================================
# Setup & Installation
# ============================================

install:
	@echo "$(BLUE)Installing backend dependencies...$(NC)"
	@which uv > /dev/null || pip install uv
	@cd services/user-service && uv sync
	@cd services/product-service && uv sync
	@cd services/order-service && uv sync
	@cd services/notification-service && uv sync
	@echo "$(GREEN)✓ Backend dependencies installed$(NC)"

install-frontend:
	@echo "$(BLUE)Installing frontend dependencies...$(NC)"
	@cd apps/web && npm install
	@echo "$(GREEN)✓ Frontend dependencies installed$(NC)"

dev-setup: install install-frontend
	@echo "$(BLUE)Setting up development environment...$(NC)"
	@if [ ! -f .env ]; then cp .env.example .env; echo "$(YELLOW)Created .env file$(NC)"; fi
	@echo "$(BLUE)Starting infrastructure services...$(NC)"
	@docker-compose up -d postgres redis rabbitmq minio
	@echo "$(YELLOW)Waiting for services to be ready...$(NC)"
	@sleep 10
	@$(MAKE) migrate
	@echo "$(GREEN)✓ Development environment ready!$(NC)"
	@echo ""
	@echo "$(YELLOW)Next steps:$(NC)"
	@echo "  1. Run 'make dev-all' to start all services"
	@echo "  2. Or run individual services with 'make dev-user', 'make dev-product', etc."
	@echo "  3. Access frontend at http://localhost:3000"

# ============================================
# Infrastructure (Docker)
# ============================================

infra-up:
	@echo "$(BLUE)Starting infrastructure services...$(NC)"
	@docker-compose up -d postgres redis rabbitmq minio prometheus grafana
	@echo "$(GREEN)✓ Infrastructure services started$(NC)"
	@echo ""
	@echo "Services available at:"
	@echo "  PostgreSQL:  localhost:5432"
	@echo "  Redis:       localhost:6379"
	@echo "  RabbitMQ:    localhost:5672 (Management UI: http://localhost:15672)"
	@echo "  MinIO:       localhost:9000 (Console: http://localhost:9001)"
	@echo "  Prometheus:  http://localhost:9090"
	@echo "  Grafana:     http://localhost:3000"

infra-down:
	@echo "$(BLUE)Stopping infrastructure services...$(NC)"
	@docker-compose stop postgres redis rabbitmq minio prometheus grafana
	@echo "$(GREEN)✓ Infrastructure services stopped$(NC)"

up:
	@echo "$(BLUE)Starting all services with Docker Compose...$(NC)"
	@docker-compose up -d
	@echo "$(GREEN)✓ All services started$(NC)"

down:
	@echo "$(BLUE)Stopping all services...$(NC)"
	@docker-compose down
	@echo "$(GREEN)✓ All services stopped$(NC)"

logs:
	@docker-compose logs -f

logs-user:
	@docker-compose logs -f user-service

logs-product:
	@docker-compose logs -f product-service

logs-order:
	@docker-compose logs -f order-service

logs-gateway:
	@docker-compose logs -f api-gateway

logs-frontend:
	@docker-compose logs -f frontend

# ============================================
# Development (Process Mode)
# ============================================

dev-user:
	@echo "$(BLUE)Starting User Service (Port 8001)...$(NC)"
	@cd services/user-service && chmod +x run.sh && ./run.sh

dev-product:
	@echo "$(BLUE)Starting Product Service (Port 8002)...$(NC)"
	@cd services/product-service && chmod +x run.sh && ./run.sh

dev-order:
	@echo "$(BLUE)Starting Order Service (Port 8003)...$(NC)"
	@cd services/order-service && chmod +x run.sh && ./run.sh

dev-notification:
	@echo "$(BLUE)Starting Notification Service (Port 8004)...$(NC)"
	@cd services/notification-service && chmod +x run.sh && ./run.sh

dev-gateway:
	@echo "$(BLUE)Starting API Gateway Service (Port 8000)...$(NC)"
	@cd infra/gateway && chmod +x run.sh && ./run.sh

dev-frontend:
	@echo "$(BLUE)Starting Frontend (Port 3000)...$(NC)"
	@cd apps/web && npm run dev

dev-all:
	@echo "$(YELLOW)Starting all services in process mode...$(NC)"
	@echo "$(RED)Note: This requires tmux or multiple terminals$(NC)"
	@echo ""
	@echo "Run in separate terminals:"
	@echo "  Terminal 1: make dev-user"
	@echo "  Terminal 2: make dev-product"
	@echo "  Terminal 3: make dev-order"
	@echo "  Terminal 4: make dev-notification"
	@echo "  Terminal 5: make dev-gateway"
	@echo "  Terminal 6: make dev-frontend"
	@echo ""
	@echo "Or use tmux script: ./scripts/start-dev.sh"

# ============================================
# Database
# ============================================

migrate: migrate-user migrate-product migrate-order
	@echo "$(GREEN)✓ All migrations completed$(NC)"

migrate-user:
	@echo "$(BLUE)Running user service migrations...$(NC)"
	@cd services/user-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ User service migrations completed$(NC)"

migrate-product:
	@echo "$(BLUE)Running product service migrations...$(NC)"
	@cd services/product-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ Product service migrations completed$(NC)"

migrate-order:
	@echo "$(BLUE)Running order service migrations...$(NC)"
	@cd services/order-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ Order service migrations completed$(NC)"

seed:
	@echo "$(BLUE)Seeding database with test data...$(NC)"
	@python scripts/seed-data.py
	@echo "$(GREEN)✓ Database seeded$(NC)"

db-reset:
	@echo "$(RED)WARNING: This will delete all data!$(NC)"
	@read -p "Are you sure? (yes/no): " confirm && [ "$$confirm" = "yes" ] || exit 1
	@docker-compose down -v
	@docker-compose up -d postgres
	@sleep 5
	@$(MAKE) migrate
	@echo "$(GREEN)✓ Database reset completed$(NC)"

# ============================================
# Testing
# ============================================

test: test-user test-product test-order test-frontend
	@echo "$(GREEN)✓ All tests completed$(NC)"

test-user:
	@echo "$(BLUE)Running user service tests...$(NC)"
	@cd services/user-service && uv run pytest -v

test-product:
	@echo "$(BLUE)Running product service tests...$(NC)"
	@cd services/product-service && uv run pytest -v

test-order:
	@echo "$(BLUE)Running order service tests...$(NC)"
	@cd services/order-service && uv run pytest -v

test-frontend:
	@echo "$(BLUE)Running frontend tests...$(NC)"
	@cd apps/web && npm run test

# ============================================
# Utilities
# ============================================

clean:
	@echo "$(BLUE)Cleaning up...$(NC)"
	@docker-compose down -v
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup completed$(NC)"

clean-frontend:
	@echo "$(BLUE)Cleaning frontend...$(NC)"
	@cd apps/web && rm -rf node_modules .next
	@echo "$(GREEN)✓ Frontend cleaned$(NC)"

# ============================================
# Quick Start
# ============================================

quickstart: dev-setup infra-up
	@echo ""
	@echo "$(GREEN)✓ Quick start completed!$(NC)"
	@echo ""
	@echo "$(YELLOW)To start developing:$(NC)"
	@echo "  make dev-all   # Start all services"
	@echo ""
	@echo "$(YELLOW)Or start services individually:$(NC)"
	@echo "  make dev-user"
	@echo "  make dev-product"
	@echo "  make dev-order"
	@echo "  make dev-notification"
	@echo "  make dev-gateway"
	@echo "  make dev-frontend"
```

### .env.example
```env
# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

# JWT
JWT_SECRET_KEY=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# MinIO
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin

# Email (for notification service)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@ecommerce.com

# Environment
ENVIRONMENT=development
DEBUG=true
```

### Service run.sh Scripts

#### services/user-service/run.sh
```bash
#!/bin/bash
set -e

echo "🚀 Starting User Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export DATABASE_URL="${DATABASE_URL:-postgresql://postgres:postgres@localhost:5432/user_db}"
export REDIS_URL="${REDIS_URL:-redis://localhost:6379/0}"
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export JWT_SECRET_KEY="${JWT_SECRET_KEY:-dev-secret-key-change-in-production}"
export JWT_ALGORITHM="${JWT_ALGORITHM:-HS256}"
export JWT_ACCESS_TOKEN_EXPIRE_MINUTES="${JWT_ACCESS_TOKEN_EXPIRE_MINUTES:-30}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "uv.lock" ]; then
    echo -e "${BLUE}Installing dependencies...${NC}"
    uv sync
fi

# Run migrations
echo -e "${BLUE}Running database migrations...${NC}"
uv run alembic upgrade head
echo -e "${GREEN}✓ Migrations completed${NC}"

# Start service
echo -e "${GREEN}✓ User Service starting on http://localhost:8001${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8001 --host 0.0.0.0
```

#### services/product-service/run.sh
```bash
#!/bin/bash
set -e

echo "🚀 Starting Product Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export DATABASE_URL="${DATABASE_URL:-postgresql://postgres:postgres@localhost:5432/product_db}"
export REDIS_URL="${REDIS_URL:-redis://localhost:6379/1}"
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export MINIO_ENDPOINT="${MINIO_ENDPOINT:-localhost:9000}"
export MINIO_ACCESS_KEY="${MINIO_ACCESS_KEY:-minioadmin}"
export MINIO_SECRET_KEY="${MINIO_SECRET_KEY:-minioadmin}"
export MINIO_BUCKET_NAME="${MINIO_BUCKET_NAME:-products}"
export MINIO_SECURE="${MINIO_SECURE:-false}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "uv.lock" ]; then
    echo -e "${BLUE}Installing dependencies...${NC}"
    uv sync
fi

# Run migrations
echo -e "${BLUE}Running database migrations...${NC}"
uv run alembic upgrade head
echo -e "${GREEN}✓ Migrations completed${NC}"

# Start service
echo -e "${GREEN}✓ Product Service starting on http://localhost:8002${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8002 --host 0.0.0.0
```

#### services/order-service/run.sh
```bash
#!/bin/bash
set -e

echo "🚀 Starting Order Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export DATABASE_URL="${DATABASE_URL:-postgresql://postgres:postgres@localhost:5432/order_db}"
export REDIS_URL="${REDIS_URL:-redis://localhost:6379/2}"
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export USER_SERVICE_URL="${USER_SERVICE_URL:-http://localhost:8001}"
export PRODUCT_SERVICE_URL="${PRODUCT_SERVICE_URL:-http://localhost:8002}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "uv.lock" ]; then
    echo -e "${BLUE}Installing dependencies...${NC}"
    uv sync
fi

# Run migrations
echo -e "${BLUE}Running database migrations...${NC}"
uv run alembic upgrade head
echo -e "${GREEN}✓ Migrations completed${NC}"

# Start service
echo -e "${GREEN}✓ Order Service starting on http://localhost:8003${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8003 --host 0.0.0.0
```

#### services/notification-service/run.sh
```bash
#!/bin/bash
set -e

echo "🚀 Starting Notification Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export SMTP_HOST="${SMTP_HOST:-smtp.gmail.com}"
export SMTP_PORT="${SMTP_PORT:-587}"
export SMTP_FROM="${SMTP_FROM:-noreply@ecommerce.com}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "uv.lock" ]; then
    echo -e "${BLUE}Installing dependencies...${NC}"
    uv sync
fi

# Start service
echo -e "${GREEN}✓ Notification Service starting on http://localhost:8004${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run python -m app.main
```

#### infra/gateway/run.sh
```bash
#!/bin/bash
set -e

echo "🚀 Starting API Gateway Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export JWT_SECRET_KEY="${JWT_SECRET_KEY:-dev-secret-key-change-in-production}"
export JWT_ALGORITHM="${JWT_ALGORITHM:-HS256}"
export USER_SERVICE_URL="${USER_SERVICE_URL:-http://localhost:8001}"
export PRODUCT_SERVICE_URL="${PRODUCT_SERVICE_URL:-http://localhost:8002}"
export ORDER_SERVICE_URL="${ORDER_SERVICE_URL:-http://localhost:8003}"
export CIRCUIT_BREAKER_THRESHOLD="${CIRCUIT_BREAKER_THRESHOLD:-5}"
export CIRCUIT_BREAKER_TIMEOUT="${CIRCUIT_BREAKER_TIMEOUT:-30}"
export MAX_RETRIES="${MAX_RETRIES:-3}"
export RETRY_BACKOFF="${RETRY_BACKOFF:-1.0}"
export CORS_ORIGINS="${CORS_ORIGINS:-[\"http://localhost:3000\"]}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "uv.lock" ]; then
    echo -e "${BLUE}Installing dependencies...${NC}"
    uv sync
fi

# Start service
echo -e "${GREEN}✓ API Gateway Service starting on http://localhost:8000${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8000 --host 0.0.0.0
```

### Helper Scripts

#### scripts/start-dev.sh (Tmux Multi-window)
```bash
#!/bin/bash
# Start all services in tmux windows

SESSION="ecommerce-dev"

# Kill existing session if exists
tmux kill-session -t $SESSION 2>/dev/null

# Create new session
tmux new-session -d -s $SESSION

# Window 0: Infrastructure logs
tmux rename-window -t $SESSION:0 'infra'
tmux send-keys -t $SESSION:0 'docker-compose logs -f postgres redis rabbitmq minio' C-m

# Window 1: User Service
tmux new-window -t $SESSION:1 -n 'user'
tmux send-keys -t $SESSION:1 'cd services/user-service && ./run.sh' C-m

# Window 2: Product Service
tmux new-window -t $SESSION:2 -n 'product'
tmux send-keys -t $SESSION:2 'cd services/product-service && ./run.sh' C-m

# Window 3: Order Service
tmux new-window -t $SESSION:3 -n 'order'
tmux send-keys -t $SESSION:3 'cd services/order-service && ./run.sh' C-m

# Window 4: Notification Service
tmux new-window -t $SESSION:4 -n 'notification'
tmux send-keys -t $SESSION:4 'cd services/notification-service && ./run.sh' C-m

# Window 5: API Gateway
tmux new-window -t $SESSION:5 -n 'gateway'
tmux send-keys -t $SESSION:5 'cd infra/gateway && ./run.sh' C-m

# Window 6: Frontend
tmux new-window -t $SESSION:6 -n 'frontend'
tmux send-keys -t $SESSION:6 'cd apps/web && npm run dev' C-m

# Select first window
tmux select-window -t $SESSION:0

# Attach to session
echo "Starting all services in tmux..."
echo "Use 'Ctrl+B' then number (0-6) to switch windows"
echo "Use 'Ctrl+B' then 'd' to detach"
echo "Use 'tmux attach -t $SESSION' to reattach"
echo ""
tmux attach-session -t $SESSION
```

#### scripts/stop-dev.sh
```bash
#!/bin/bash
# Stop all development processes

echo "Stopping all development services..."

# Kill tmux session
tmux kill-session -t ecommerce-dev 2>/dev/null

# Kill any remaining processes on the ports
lsof -ti:8000 | xargs kill -9 2>/dev/null  # API Gateway
lsof -ti:8001 | xargs kill -9 2>/dev/null  # User Service
lsof -ti:8002 | xargs kill -9 2>/dev/null  # Product Service
lsof -ti:8003 | xargs kill -9 2>/dev/null  # Order Service
lsof -ti:8004 | xargs kill -9 2>/dev/null  # Notification Service
lsof -ti:3000 | xargs kill -9 2>/dev/null  # Frontend

echo "✓ All services stopped"
```

---

## 💻 Coding Principles & Guidelines

### 🎯 Core Principles (AI Agent MUST Follow)

```
┌─────────────────────────────────────────────────────────────┐
│        CODING PRINCIPLES - LUÔN GHI NHỚ VÀ APPLY            │
└─────────────────────────────────────────────────────────────┘

0. CHECKLIST-DRIVEN DEVELOPMENT (QUAN TRỌNG NHẤT!)
   ✓ LUÔN base vào Implementation Checklist trong file này
   ✓ Làm lần lượt từng item trong checklist
   ✓ KHÔNG skip bất kỳ item nào
   ✓ Xong item nào CHECK OFF ngay: - [ ] → - [x]
   ✓ Verify (test + manual check) sau mỗi item
   ✓ Chỉ proceed khi item hiện tại PASS hết tests
   ✓ Report progress: "Completed Step X.Y - [Item name]"
   
   Workflow:
     - [ ] Read checklist item
     - [ ] Understand requirements
     - [ ] Generate code
     - [ ] Write tests
     - [ ] Run tests → PASS
     - [x] Check off item ← DONE
     - [ ] Next item

1. STRUCTURE & MODULARITY
   ✓ Mỗi file = 1 class/module với 1 responsibility duy nhất
   ✓ Layers rõ ràng: Domain → Application → Infrastructure → API
   ✓ Không mix concerns (business logic ≠ database logic ≠ API logic)

2. SOLID PRINCIPLES
   ✓ Single Responsibility: 1 class = 1 lý do thay đổi
   ✓ Open/Closed: Extend, không modify existing code
   ✓ Dependency Inversion: Domain không depend Infrastructure
   ✓ Interface Segregation: Interface nhỏ, focused

3. CLEAN CODE
   ✓ Naming: Rõ ràng, self-explanatory (getUserById, not getData)
   ✓ Functions: Ngắn (≤20 lines), làm 1 việc, avoid side effects
   ✓ DRY: Không duplicate code, extract common logic
   ✓ KISS: Keep it simple, không over-engineer
   ✓ YAGNI: Chỉ code cái cần thiết, không code "cho sau này"

4. VALIDATION & INPUT
   ✓ Validate TẤT CẢ inputs (API requests, user input, external data)
   ✓ Validation layers: Value Objects → Pydantic schemas → API validation
   ✓ Fail fast: Invalid data → Raise exception ngay
   ✓ Clear error messages: "Email already exists" thay vì "Error"

5. DATABASE & QUERIES
   ✓ Tránh N+1 queries: Use eager loading, joinedload, selectinload
   ✓ Batch operations khi có thể (bulk insert/update)
   ✓ Index trên foreign keys và search columns
   ✓ Transactions: Use case = 1 transaction boundary

6. ERROR HANDLING & LOGGING
   ✓ KHÔNG silent fail: Log ALL errors
   ✓ Exception hierarchy: Domain → Application → HTTP exceptions
   ✓ Logging có context: user_id, request_id, timestamp
   ✓ Log levels đúng: ERROR (exceptions), WARNING (degraded), INFO (business events)

7. CONFIGURATION
   ✓ ZERO hardcoded values: DB URLs, API keys, ports, timeouts
   ✓ Use environment variables: .env cho dev, secrets cho production
   ✓ Config validation: Fail early nếu missing required config
   ✓ Different configs: development, staging, production

8. TESTING (CRITICAL!)
   ✓ Code XONG → Write tests NGAY → Run tests → Verify
   ✓ Coverage minimums: Domain 90%, VOs 95%, Use Cases 85%, APIs 75%
   ✓ Test layers: Unit (domain) → Integration (infra) → E2E (API)
   ✓ Test related flows: Sửa User Service → Test Order Service

9. TYPE SAFETY
   ✓ Python: Type hints cho TẤT CẢ functions (params + return)
   ✓ TypeScript: Explicit types, NO `any` (dùng `unknown` nếu cần)
   ✓ Validate types runtime: Pydantic (Python), Zod (TypeScript)

10. DOCUMENTATION
    ✓ Public classes/functions: PHẢI có docstring (Google style)
    ✓ Complex business logic: Thêm comments giải thích WHY
    ✓ API endpoints: Auto-generated OpenAPI/Swagger
    ✓ README: Setup instructions, architecture overview

11. ASYNC/AWAIT
    ✓ ALL I/O operations: async (database, HTTP, file, cache)
    ✓ Await properly: Không forget await
    ✓ Concurrent when possible: asyncio.gather() cho parallel operations
    ✓ Không block event loop: Không dùng time.sleep(), use asyncio.sleep()

12. SECURITY
    ✓ Passwords: LUÔN hash (bcrypt), KHÔNG store plain text
    ✓ SQL Injection: Dùng ORM parameterized queries, KHÔNG string concat
    ✓ Authentication: JWT với expiration, refresh token rotation
    ✓ Authorization: Check permissions ở API layer
    ✓ Input sanitization: Validate + sanitize user inputs
```

### ⚡ Quick Checklist Trước Khi Commit

```
□ Type hints đầy đủ (Python) hoặc explicit types (TypeScript)
□ Docstrings cho public methods
□ No hardcoded values (check config)
□ Error handling proper (try/except có log)
□ Tests written và PASSED
□ Coverage ≥ required minimum
□ No N+1 queries
□ Async/await đúng cách
□ Follow DDD layers (dependencies inward)
□ Run linter: ruff/eslint passed
□ Run formatter: black/prettier
```

---

### General Coding Standards

#### Python Backend (FastAPI + DDD)

**1. Code Organization:**
- Mỗi file chỉ chứa 1 class hoặc 1 nhóm functions liên quan
- File names: snake_case (user_repository.py)
- Class names: PascalCase (UserRepository)
- Function names: snake_case (create_user)
- Constants: UPPER_SNAKE_CASE (MAX_LOGIN_ATTEMPTS)

**2. Type Hints:**
- PHẢI có type hints cho tất cả functions
- Sử dụng `from __future__ import annotations` cho forward references
- Example: `async def get_user(user_id: UUID) -> Optional[User]:`

**3. Docstrings:**
- Tất cả public classes và functions PHẢI có docstring
- Format: Google style docstring
```python
def register_user(email: str, password: str) -> User:
    """
    Register a new user account.
    
    Args:
        email: User email address
        password: Plain text password (will be hashed)
    
    Returns:
        User: Created user entity
    
    Raises:
        UserAlreadyExistsException: If email already registered
        InvalidPasswordException: If password doesn't meet requirements
    """
```

**4. Error Handling:**
- Domain Layer: Raise domain exceptions (InvalidUserStateException)
- Application Layer: Catch domain exceptions, transform to application exceptions
- API Layer: Catch all exceptions, return proper HTTP responses
- KHÔNG được silent fail - luôn log errors

**5. Validation:**
- Input validation trong Value Objects
- Business rule validation trong Entities
- Request validation trong Pydantic schemas
- Database constraints cho data integrity

**6. Async/Await:**
- Tất cả I/O operations phải async (database, HTTP calls, file operations)
- Sử dụng `async def` và `await` đúng cách
- Không block event loop

**7. DDD Rules:**
- Domain Layer: Pure Python, KHÔNG import FastAPI, SQLAlchemy, hay bất kỳ framework nào
- Repository Interfaces trong Domain, Implementations trong Infrastructure
- Use Cases trong Application, không để business logic trong API Layer
- Entities có methods cho business logic, không phải anemic models

#### TypeScript Frontend (Next.js + Redux Toolkit)

**1. Code Organization:**
- Component files: PascalCase (ProductCard.tsx)
- Utility files: camelCase (apiClient.ts)
- Hook files: use-* prefix (use-auth.ts)
- Type files: *.types.ts hoặc types/

**2. TypeScript:**
- PHẢI có explicit types, KHÔNG dùng `any` trừ khi thực sự cần thiết
- Interface cho objects, Type cho unions/primitives
- Export types từ centralized types/ folder

**3. Component Structure:**
- Mỗi component trong 1 file riêng
- Props interface phải export
- Use React hooks đúng cách (dependency arrays)
- Prefer functional components, không dùng class components

**4. Redux Toolkit:**
- Mỗi slice trong file riêng
- Async thunks cho API calls
- Selectors export từ slice
- Typed hooks (useAppDispatch, useAppSelector)

**5. Styling:**
- Tailwind CSS utility classes
- Shadcn/UI components customized
- No inline styles unless necessary
- Responsive design: mobile-first

### Development Process & Testing Workflow

> **QUAN TRỌNG:** Sau khi code XONG mỗi component/feature, PHẢI follow flow này:

```
┌─────────────────────────────────────────────────────────────┐
│              DEVELOPMENT & TESTING WORKFLOW                  │
└─────────────────────────────────────────────────────────────┘

Step 1: IMPLEMENT
    ↓
    Viết code cho feature/component
    (Domain → Application → Infrastructure → API)
    
Step 2: WRITE TESTS
    ↓
    Viết tests cho code vừa implement:
    - Unit tests (domain entities, value objects, use cases)
    - Integration tests (repositories, external services)
    - E2E tests (API endpoints)
    
Step 3: RUN TESTS
    ↓
    Chạy tests:
    - `pytest tests/unit/` - Unit tests
    - `pytest tests/integration/` - Integration tests
    - `pytest tests/e2e/` - E2E tests
    ↓
    ❌ FAILED → Fix code → Re-run tests
    ✅ PASSED → Continue
    
Step 4: TEST RELATED FLOWS
    ↓
    Test các luồng liên quan:
    - Nếu sửa User Service → Test Order Service (depends on User)
    - Nếu sửa Product Service → Test Order Service (depends on Product)
    - Test event flow (RabbitMQ)
    - Test integration giữa services
    
Step 5: MANUAL TESTING
    ↓
    - Start service: `make dev-user` hoặc `./run.sh`
    - Test endpoints với curl/Postman
    - Verify logs
    - Check metrics (/metrics endpoint)
    - Check health (/health endpoint)
    
Step 6: CODE REVIEW CHECKLIST
    ↓
    ✅ Type hints đầy đủ
    ✅ Docstrings đầy đủ
    ✅ Error handling proper
    ✅ Tests passed
    ✅ No hardcoded values (use config)
    ✅ Logging statements added
    ✅ Follow DDD layers (dependencies đúng hướng)
    
Step 7: COMMIT
    ↓
    Git commit với message rõ ràng
    Format: "feat(user): implement user registration use case"
```

### Testing Requirements

**PHẢI test sau mỗi task:**

1. **Implement Domain Entity/Value Object** → 
   - Write unit tests
   - Test business rules
   - Test validation
   - Test immutability (for VOs)

2. **Implement Use Case** →
   - Write unit tests (mock repository)
   - Test happy path
   - Test error cases
   - Test business logic

3. **Implement Repository** →
   - Write integration tests (real database)
   - Test CRUD operations
   - Test queries
   - Test entity-model mapping

4. **Implement API Endpoint** →
   - Write E2E tests (real HTTP calls)
   - Test authentication
   - Test authorization
   - Test validation errors
   - Test success responses

5. **Implement Frontend Component** →
   - Write component tests (React Testing Library)
   - Test user interactions
   - Test state changes (Redux)
   - Test API integration

**Test Interdependencies:**

```
User Service Changes → Test:
  ✓ User Service tests
  ✓ Product Service (vendor_id references)
  ✓ Order Service (customer_id references)
  ✓ Event subscribers (notification service)

Product Service Changes → Test:
  ✓ Product Service tests
  ✓ Order Service (product_id references)
  ✓ Event subscribers

Order Service Changes → Test:
  ✓ Order Service tests
  ✓ Event subscribers (notification service)
  ✓ Frontend order flow

Frontend Changes → Test:
  ✓ Component tests
  ✓ Redux state tests
  ✓ Integration with backend APIs
  ✓ E2E user flows
```

### Code Quality Gates

**Mỗi task PHẢI pass:**

1. ✅ **Type Check**: `mypy app/` (Python) hoặc `tsc --noEmit` (TypeScript)
2. ✅ **Linting**: `ruff check .` hoặc `eslint .`
3. ✅ **Formatting**: `black .` hoặc `prettier --check .`
4. ✅ **Unit Tests**: Coverage ≥ 80%
5. ✅ **Integration Tests**: All passed
6. ✅ **E2E Tests**: Critical paths passed
7. ✅ **Manual Testing**: Service starts without errors
8. ✅ **Health Check**: `/health` returns 200
9. ✅ **Metrics**: `/metrics` working

---

## 🧪 Testing Strategy

### Test Structure & Organization

```
tests/
├── unit/                          # Unit Tests (fast, no external dependencies)
│   ├── domain/
│   │   ├── entities/
│   │   │   ├── test_user_entity.py
│   │   │   └── test_product_entity.py
│   │   ├── value_objects/
│   │   │   ├── test_email_vo.py
│   │   │   ├── test_password_vo.py
│   │   │   └── test_money_vo.py
│   │   └── services/
│   │       └── test_domain_services.py
│   └── application/
│       └── use_cases/
│           ├── test_register_user.py
│           ├── test_create_order.py
│           └── test_create_product.py
│
├── integration/                   # Integration Tests (database, external services)
│   ├── repositories/
│   │   ├── test_user_repository.py
│   │   ├── test_product_repository.py
│   │   └── test_order_repository.py
│   ├── external/
│   │   ├── test_user_service_client.py
│   │   └── test_product_service_client.py
│   └── messaging/
│       ├── test_rabbitmq_publisher.py
│       └── test_rabbitmq_consumer.py
│
├── e2e/                           # End-to-End Tests (full HTTP requests)
│   ├── test_auth_flow.py
│   ├── test_product_flow.py
│   └── test_order_flow.py
│
└── conftest.py                    # Pytest fixtures
```

### Testing Requirements by Layer

#### 1. Domain Layer Tests (Unit Tests)

**Mục đích:** Test business logic, KHÔNG có external dependencies

**Test gì:**
- ✅ Entity creation và validation
- ✅ Entity business methods (verify_email, deactivate, update_profile)
- ✅ Value Object validation
- ✅ Value Object immutability
- ✅ Domain events generation
- ✅ Business rules và invariants

**Ví dụ test cases:**
```
User Entity:
  ✓ test_create_user_success
  ✓ test_create_user_with_invalid_email_raises_exception
  ✓ test_verify_email_updates_status
  ✓ test_cannot_verify_already_verified_user
  ✓ test_user_registered_event_is_raised
  ✓ test_update_profile_updates_timestamp

Email Value Object:
  ✓ test_valid_email_creation
  ✓ test_invalid_email_raises_exception
  ✓ test_email_is_immutable

Password Value Object:
  ✓ test_password_is_hashed
  ✓ test_password_verification
  ✓ test_weak_password_raises_exception
```

**Tools:** pytest, NO database, NO mocks needed

#### 2. Application Layer Tests (Unit Tests with Mocks)

**Mục đích:** Test use cases logic, mock repositories

**Test gì:**
- ✅ Use case happy path
- ✅ Use case error handling
- ✅ Command validation
- ✅ Result mapping
- ✅ Repository interactions (mocked)
- ✅ Domain events publishing

**Ví dụ test cases:**
```
RegisterUserUseCase:
  ✓ test_register_user_success (mock repository)
  ✓ test_register_user_duplicate_email_raises_exception
  ✓ test_register_user_duplicate_username_raises_exception
  ✓ test_user_registered_event_published
  ✓ test_invalid_command_raises_exception

CreateOrderUseCase:
  ✓ test_create_order_success
  ✓ test_create_order_with_invalid_product_fails
  ✓ test_create_order_with_insufficient_quantity_fails
  ✓ test_order_total_calculated_correctly
  ✓ test_multi_vendor_order_splits_correctly
```

**Tools:** pytest, pytest-mock, unittest.mock

#### 3. Infrastructure Layer Tests (Integration Tests)

**Mục đích:** Test infrastructure implementations với real dependencies

**Test gì:**
- ✅ Repository CRUD operations (real database)
- ✅ Entity ↔ Model mapping
- ✅ Database queries
- ✅ RabbitMQ message publishing/consuming
- ✅ MinIO file upload/delete
- ✅ Redis caching
- ✅ External HTTP clients

**Ví dụ test cases:**
```
UserRepositoryImpl:
  ✓ test_save_new_user (real database)
  ✓ test_update_existing_user
  ✓ test_find_by_id
  ✓ test_find_by_email
  ✓ test_find_by_username
  ✓ test_exists_by_email
  ✓ test_delete_user
  ✓ test_entity_to_model_mapping
  ✓ test_model_to_entity_mapping

RabbitMQPublisher:
  ✓ test_publish_event_success (real RabbitMQ or testcontainers)
  ✓ test_publish_event_connection_error

MinIOStorageService:
  ✓ test_upload_file_success
  ✓ test_delete_file_success
  ✓ test_bucket_creation
```

**Tools:** pytest, pytest-asyncio, testcontainers (for Docker services), real DB

#### 4. API Layer Tests (E2E Tests)

**Mục đích:** Test complete HTTP request/response flow

**Test gì:**
- ✅ Complete user flows (register → login → use feature)
- ✅ Authentication & authorization
- ✅ Request validation
- ✅ Response format
- ✅ HTTP status codes
- ✅ Error responses

**Ví dụ test scenarios:**
```
Auth Flow:
  ✓ test_register_new_user_returns_201
  ✓ test_login_with_valid_credentials_returns_token
  ✓ test_login_with_invalid_credentials_returns_401
  ✓ test_refresh_token_returns_new_access_token
  ✓ test_protected_endpoint_without_token_returns_401
  ✓ test_protected_endpoint_with_valid_token_returns_200

Product Flow:
  ✓ test_vendor_can_create_product
  ✓ test_customer_cannot_create_product (403)
  ✓ test_get_products_with_filters
  ✓ test_upload_product_images
  ✓ test_update_own_product_success
  ✓ test_cannot_update_other_vendor_product (403)

Order Flow:
  ✓ test_create_order_success
  ✓ test_create_order_out_of_stock_fails
  ✓ test_create_order_invalid_product_fails
  ✓ test_get_customer_orders
  ✓ test_vendor_can_see_relevant_orders_only
  ✓ test_update_order_status_by_vendor
  ✓ test_order_created_event_triggers_notification
```

**Tools:** pytest, httpx, FastAPI TestClient

#### 5. Frontend Tests

**Test gì:**
- ✅ Component rendering
- ✅ User interactions (click, submit, type)
- ✅ Redux state changes
- ✅ API integration (mocked)
- ✅ Form validation
- ✅ Error handling

**Ví dụ test cases:**
```
LoginForm Component:
  ✓ renders login form correctly
  ✓ validates username field (min 3 chars)
  ✓ validates password field (min 8 chars)
  ✓ submits form and dispatches login action
  ✓ shows error message on login failure
  ✓ redirects to dashboard on success

ProductCard Component:
  ✓ renders product info correctly
  ✓ displays discount badge if compare_price exists
  ✓ add to cart button dispatches addItem action
  ✓ shows toast notification on add to cart

Redux Auth Slice:
  ✓ login thunk updates state on success
  ✓ login thunk sets error on failure
  ✓ logout clears auth state
  ✓ state persists to localStorage

Redux Cart Slice:
  ✓ addItem adds new item to cart
  ✓ addItem increases quantity if item exists
  ✓ removeItem removes item from cart
  ✓ updateQuantity updates item quantity
  ✓ clearCart empties cart
  ✓ selectors calculate totals correctly
```

**Tools:** Jest, React Testing Library, @testing-library/user-event, MSW (Mock Service Worker)

### Test Coverage Requirements

| Layer | Minimum Coverage | Type |
|-------|-----------------|------|
| Domain Entities | 90% | Unit |
| Value Objects | 95% | Unit |
| Use Cases | 85% | Unit |
| Repositories | 80% | Integration |
| API Endpoints | 75% | E2E |
| Frontend Components | 70% | Unit + Integration |

### Test Data Management

**Fixtures & Factories:**
```python
# tests/factories.py
from datetime import datetime
from uuid import uuid4

def create_test_user(**kwargs):
    """Factory for test user"""
    defaults = {
        "id": uuid4(),
        "email": "test@example.com",
        "username": "testuser",
        "password_hash": "hashed_password",
        "role": "customer",
        "is_active": True,
        "is_verified": False,
    }
    defaults.update(kwargs)
    return defaults

def create_test_product(**kwargs):
    """Factory for test product"""
    defaults = {
        "id": uuid4(),
        "name": "Test Product",
        "slug": "test-product",
        "price": 99.99,
        "quantity": 100,
        "vendor_id": uuid4(),
    }
    defaults.update(kwargs)
    return defaults
```

**Database Seeding for Tests:**
```python
# tests/seed_test_data.py
async def seed_test_database(session):
    """Seed database với test data"""
    # Create test users
    admin = create_test_user(role="admin", email="admin@test.com")
    vendor = create_test_user(role="vendor", email="vendor@test.com")
    customer = create_test_user(role="customer", email="customer@test.com")
    
    # Create test products
    products = [
        create_test_product(name=f"Product {i}", vendor_id=vendor["id"])
        for i in range(10)
    ]
    
    # Save to database
    # ...
    
    return {
        "admin": admin,
        "vendor": vendor,
        "customer": customer,
        "products": products,
    }
```

### Test Execution Order

**Mỗi service phải test theo thứ tự:**

```
1. Unit Tests (Domain)           → PASS → 
2. Unit Tests (Application)      → PASS →
3. Integration Tests (Infra)     → PASS →
4. E2E Tests (API)               → PASS →
5. Cross-Service Integration     → PASS →
6. Manual Testing                → PASS →
7. Commit & Deploy
```

**Commands:**
```bash
# Run tests theo thứ tự
pytest tests/unit/domain/          # Domain layer
pytest tests/unit/application/     # Application layer
pytest tests/integration/          # Infrastructure layer
pytest tests/e2e/                  # API layer

# Run all với coverage
pytest --cov=app --cov-report=html

# Run specific test
pytest tests/unit/domain/test_user_entity.py::test_verify_email -v
```

### Regression Testing

**Sau khi sửa code, PHẢI test:**

1. **Sửa Domain Entity** →
   - Re-run unit tests cho entity đó
   - Re-run use cases sử dụng entity đó
   - Re-run integration tests liên quan

2. **Sửa Use Case** →
   - Re-run unit tests cho use case
   - Re-run E2E tests cho API endpoint sử dụng use case
   - Re-run related use cases

3. **Sửa Repository** →
   - Re-run integration tests cho repository
   - Re-run E2E tests sử dụng repository

4. **Sửa API Endpoint** →
   - Re-run E2E tests cho endpoint
   - Re-run frontend tests tương tác với endpoint

### Continuous Testing

**Pre-commit Hooks:**
```bash
# .git/hooks/pre-commit
#!/bin/bash
echo "Running tests before commit..."

# Type check
mypy app/
if [ $? -ne 0 ]; then
    echo "❌ Type check failed"
    exit 1
fi

# Linting
ruff check .
if [ $? -ne 0 ]; then
    echo "❌ Linting failed"
    exit 1
fi

# Unit tests only (fast)
pytest tests/unit/ -v
if [ $? -ne 0 ]; then
    echo "❌ Unit tests failed"
    exit 1
fi

echo "✅ All checks passed"
```

### Test-Driven Development (TDD) Process

**Recommended workflow:**

```
1. Write failing test first     (Red)
    ↓
2. Write minimal code to pass   (Green)
    ↓
3. Refactor code               (Refactor)
    ↓
4. Re-run tests                (Ensure still Green)
    ↓
5. Repeat for next feature
```

**Example TDD Flow:**
```
Task: Implement User Email Verification

1. Write test first:
   test_verify_email_updates_status() → FAIL (method doesn't exist)

2. Implement minimal code:
   def verify_email(self): 
       self.is_verified = True  → PASS

3. Add business rule test:
   test_cannot_verify_twice() → FAIL

4. Update code:
   def verify_email(self):
       if self.is_verified:
           raise InvalidUserStateException(...)
       self.is_verified = True  → PASS

5. Add more tests:
   test_verify_email_emits_event() → Implement → PASS

6. Refactor if needed, ensure tests still pass
```

---

## 🚀 Deployment

### Production Checklist

1. **Environment Variables:**
   - [ ] Change `JWT_SECRET_KEY` to strong random value
   - [ ] Set `ENVIRONMENT=production`
   - [ ] Set `DEBUG=false`
   - [ ] Configure real SMTP credentials
   - [ ] Set strong database passwords
   - [ ] Configure MinIO with proper access keys

2. **Database:**
   - [ ] Run all migrations
   - [ ] Set up automated backups
   - [ ] Configure connection pooling
   - [ ] Enable SSL connections

3. **Security:**
   - [ ] Enable HTTPS/TLS
   - [ ] Configure CORS properly
   - [ ] Set up rate limiting
   - [ ] Enable security headers
   - [ ] Configure firewall rules

4. **Monitoring:**
   - [ ] Verify Prometheus is scraping all services
   - [ ] Import Grafana dashboards
   - [ ] Set up alerts
   - [ ] Configure log aggregation

5. **Performance:**
   - [ ] Configure Redis cache properly
   - [ ] Set up CDN for static assets
   - [ ] Enable database query optimization
   - [ ] Configure load balancing

### Docker Compose Production
```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  user-service:
    image: your-registry/user-service:latest
    restart: always
    environment:
      ENVIRONMENT: production
      DEBUG: "false"
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '1'
          memory: 512M
```

---

## 🔒 Security Requirements

### Password Policy
- Minimum 8 characters
- At least 1 uppercase letter
- At least 1 lowercase letter
- At least 1 number
- At least 1 special character

### Password Hashing
```python
import bcrypt

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )
```

### CORS Configuration
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.post("/api/v1/auth/login")
@limiter.limit("5/minute")
async def login(request: Request):
    pass
```

### Security Headers
```python
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from starlette.middleware import Middleware

middleware = [
    Middleware(
        TrustedHostMiddleware,
        allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
    )
]

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response
```

---

## ⚠️ Error Handling

### Custom Exceptions
```python
# shared/exceptions.py
from fastapi import HTTPException, status

class NotFoundException(HTTPException):
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)

class UnauthorizedException(HTTPException):
    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail)

class ForbiddenException(HTTPException):
    def __init__(self, detail: str = "Forbidden"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)

class BadRequestException(HTTPException):
    def __init__(self, detail: str = "Bad request"):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)

class ConflictException(HTTPException):
    def __init__(self, detail: str = "Resource already exists"):
        super().__init__(status_code=status.HTTP_409_CONFLICT, detail=detail)
```

### Global Exception Handler
```python
# In main.py
from fastapi import Request
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger(__name__)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "message": "An unexpected error occurred",
            "request_id": request.headers.get("X-Request-ID", "unknown")
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "status_code": exc.status_code
        }
    )
```

### Error Response Format
```json
{
  "error": "Validation error",
  "status_code": 400,
  "details": [
    {
      "field": "email",
      "message": "Invalid email format"
    },
    {
      "field": "password",
      "message": "Password must be at least 8 characters"
    }
  ],
  "request_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

---

## 📝 Additional Notes

### Development Best Practices

1. **Code Style:**
   - Use Black for code formatting
   - Use isort for import sorting
   - Use pylint/flake8 for linting
   - Type hints for all functions

2. **Git Workflow:**
   - Feature branches: `feature/user-registration`
   - Bug fixes: `bugfix/order-calculation`
   - Commit messages: Conventional Commits format

3. **Database Migrations:**
   - Use Alembic for all schema changes
   - Never modify migrations after merging
   - Test migrations on staging first

4. **API Versioning:**
   - Use URL versioning: `/api/v1/`, `/api/v2/`
   - Maintain backward compatibility for at least 6 months
   - Deprecate old versions gradually

### Future Enhancements

1. **Phase 2:**
   - Shopping cart service
   - Wishlist functionality
   - Product reviews and ratings
   - Advanced search with Elasticsearch

2. **Phase 3:**
   - Payment gateway integration (Stripe, PayPal)
   - Shipping provider integration
   - Real-time chat support
   - Analytics dashboard

3. **Phase 4:**
   - Mobile app (React Native)
   - Recommendation engine (ML)
   - Multi-language support
   - Multi-currency support

---

## ✅ Implementation Checklist for AI Agent

Khi bạn giao file này cho AI agent, agent cần thực hiện theo thứ tự:

### Step 1: Project Setup
- [ ] Create root directory structure (`apps/`, `services/`, `infra/`, `scripts/`, `docs/`, `shared/`)
- [ ] Create Makefile
- [ ] Create docker-compose.yml (full stack)
- [ ] Create docker-compose.dev.yml (dev mode)
- [ ] Create .env.example
- [ ] Create .gitignore
- [ ] Create shared modules (Python)
- [ ] Create README.md (root)

### Step 2: Infrastructure Setup
- [ ] Create `infra/docker/nginx/` configs
- [ ] Create `infra/monitoring/prometheus/` configs
- [ ] Create `infra/monitoring/grafana/` dashboards
- [ ] Create init-db.sql
- [ ] Create scripts/ (setup.sh, deploy.sh, backup.sh, restore.sh, seed-data.py, migrate-all.sh)
- [ ] Test Docker Compose infrastructure only (postgres, redis, rabbitmq, minio, prometheus, grafana)

### Step 3: Backend - User Service (DDD Architecture)

#### 3.1: Domain Layer
- [ ] Create entities/user.py với business methods (create, verify_email, deactivate, update_profile, change_password)
- [ ] **→ TEST:** Write unit tests cho User entity (test_user_entity.py)
- [ ] **→ RUN:** `pytest tests/unit/domain/entities/test_user_entity.py -v`
- [ ] **→ VERIFY:** All domain business rules work correctly
- [ ] Create value_objects/ (email.py, password.py, role.py)
- [ ] **→ TEST:** Write unit tests cho VOs (test_email_vo.py, test_password_vo.py, test_role_vo.py)
- [ ] **→ RUN:** `pytest tests/unit/domain/value_objects/ -v`
- [ ] **→ VERIFY:** Validation và immutability works
- [ ] Create repositories/user_repository.py (interface only)
- [ ] Create events/ (user_registered.py, user_verified.py)
- [ ] Create exceptions/ (user_exceptions.py)

#### 3.2: Application Layer
- [ ] Create use_cases/register_user.py (Command, Result, UseCase class)
- [ ] **→ TEST:** Write unit tests (mock repository) - test_register_user.py
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/test_register_user.py -v`
- [ ] **→ VERIFY:** Happy path + error cases work
- [ ] Create use_cases/authenticate_user.py
- [ ] **→ TEST:** Write unit tests - test_authenticate_user.py
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/test_authenticate_user.py -v`
- [ ] Create use_cases/update_profile.py
- [ ] **→ TEST:** Write unit tests - test_update_profile.py
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/ -v` (all use cases)
- [ ] **→ VERIFY:** All use cases pass tests

#### 3.3: Infrastructure Layer
- [ ] Create persistence/models/user_model.py (SQLAlchemy ORM)
- [ ] Create persistence/repositories/user_repository_impl.py
- [ ] **→ TEST:** Write integration tests (real database) - test_user_repository.py
- [ ] **→ RUN:** `pytest tests/integration/repositories/test_user_repository.py -v`
- [ ] **→ VERIFY:** CRUD operations work, entity-model mapping correct
- [ ] Setup database.py (SQLAlchemy async engine, session)
- [ ] Create messaging/rabbitmq_publisher.py
- [ ] **→ TEST:** Write integration tests - test_rabbitmq_publisher.py
- [ ] **→ RUN:** `pytest tests/integration/messaging/test_rabbitmq_publisher.py -v`
- [ ] Create security/ (jwt_service.py, password_hasher.py)
- [ ] Create cache/redis_cache.py
- [ ] **→ TEST:** Write integration tests cho cache
- [ ] **→ RUN:** `pytest tests/integration/ -v` (all infrastructure tests)

#### 3.4: API Layer
- [ ] Create api/v1/auth.py (register, login, logout, refresh endpoints)
- [ ] Create api/v1/users.py (get user, update profile endpoints)
- [ ] Create api/schemas/ (auth_schema.py, user_schema.py) - Pydantic
- [ ] **→ TEST:** Write E2E tests - test_auth_api.py, test_users_api.py
- [ ] **→ RUN:** `pytest tests/e2e/test_auth_api.py -v`
- [ ] **→ VERIFY:** 
  - POST /register returns 201
  - POST /login returns tokens
  - Protected endpoints work with JWT
  - Validation errors return 400
  - Unauthorized returns 401

#### 3.5: Integration & Setup
- [ ] Setup main.py (FastAPI app, routers, middleware, exception handlers)
- [ ] Setup config.py (load env vars, settings)
- [ ] Setup Alembic migrations
- [ ] **→ RUN:** `alembic upgrade head` - Verify migrations work
- [ ] Setup health check endpoint
- [ ] Setup Prometheus metrics endpoint
- [ ] Create Dockerfile
- [ ] Create run.sh script
- [ ] **→ MANUAL TEST:** 
  - Run `./run.sh`
  - Check http://localhost:8001/health
  - Check http://localhost:8001/metrics
  - Test với curl/Postman
- [ ] **→ RUN ALL TESTS:** `pytest -v --cov=app`
- [ ] **→ VERIFY:** Coverage ≥ 80%

### Step 4: Backend - Product Service (DDD Architecture)

#### 4.1: Domain Layer
- [ ] Create entities/product.py (create, update_price, update_inventory, deactivate)
- [ ] Create entities/category.py (create, update, set_parent)
- [ ] **→ TEST:** Unit tests cho entities
- [ ] **→ RUN:** `pytest tests/unit/domain/entities/ -v`
- [ ] Create value_objects/money.py, sku.py, inventory.py
- [ ] **→ TEST:** Unit tests cho VOs
- [ ] **→ RUN:** `pytest tests/unit/domain/value_objects/ -v`
- [ ] Create repositories interfaces
- [ ] Create events/, exceptions/

#### 4.2: Application Layer
- [ ] Create use_cases/create_product.py
- [ ] **→ TEST:** Unit tests (mock repository)
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/test_create_product.py -v`
- [ ] Create use_cases/update_product.py, upload_image.py, manage_inventory.py
- [ ] **→ TEST:** Unit tests for each use case
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/ -v`
- [ ] **→ VERIFY:** All use cases logic correct

#### 4.3: Infrastructure Layer
- [ ] Create persistence/models/ (product_model.py, category_model.py, product_image_model.py)
- [ ] Create persistence/repositories/product_repository_impl.py
- [ ] **→ TEST:** Integration tests (real database)
- [ ] **→ RUN:** `pytest tests/integration/repositories/ -v`
- [ ] **→ VERIFY:** Database operations work
- [ ] Create storage/minio_service.py (upload, delete, get_url)
- [ ] **→ TEST:** Integration tests cho MinIO
- [ ] **→ RUN:** `pytest tests/integration/storage/test_minio_service.py -v`
- [ ] **→ VERIFY:** File upload/delete works
- [ ] Create messaging/rabbitmq_publisher.py
- [ ] **→ TEST:** Integration test publish events

#### 4.4: API Layer
- [ ] Create api/v1/products.py (CRUD endpoints)
- [ ] Create api/v1/categories.py (CRUD endpoints)
- [ ] Create api/schemas/
- [ ] **→ TEST:** E2E tests - test_products_api.py, test_categories_api.py
- [ ] **→ RUN:** `pytest tests/e2e/ -v`
- [ ] **→ VERIFY:**
  - GET /products works with filters
  - POST /products (vendor) returns 201
  - POST /products (customer) returns 403
  - Image upload works (multipart/form-data)
  - DELETE /products (own product) works
  - DELETE /products (other's product) returns 403

#### 4.5: Integration & Validation
- [ ] Setup Alembic migrations
- [ ] Create Dockerfile, run.sh
- [ ] **→ MANUAL TEST:** Run service standalone
- [ ] **→ RUN ALL TESTS:** `pytest -v --cov=app`
- [ ] **→ VERIFY:** Coverage ≥ 80%
- [ ] **→ CROSS-SERVICE TEST:** Test Order Service can fetch product data

### Step 5: Backend - Order Service (DDD Architecture)

#### 5.1: Domain Layer
- [ ] Create entities/order.py (Order aggregate root - create, add_item, confirm, ship, cancel, calculate_total)
- [ ] Create entities/order_item.py (belongs to Order)
- [ ] **→ TEST:** Unit tests cho Order aggregate
- [ ] **→ RUN:** `pytest tests/unit/domain/entities/test_order_entity.py -v`
- [ ] **→ VERIFY:** 
  - Order total calculated correctly
  - Status transitions work (PENDING → CONFIRMED → SHIPPED → DELIVERED)
  - Cannot ship/cancel invalid statuses
  - OrderItems managed properly through Order
- [ ] Create value_objects/ (money.py, address.py, order_status.py, payment_method.py)
- [ ] **→ TEST:** Unit tests cho VOs (especially OrderStatus transitions)
- [ ] **→ RUN:** `pytest tests/unit/domain/value_objects/ -v`
- [ ] Create repositories/, events/, exceptions/

#### 5.2: Application Layer
- [ ] Create use_cases/create_order.py
  - Logic: Verify customer, verify products, calculate total, create Order, publish event
- [ ] **→ TEST:** Unit tests (mock repository, mock external services)
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/test_create_order.py -v`
- [ ] **→ VERIFY:**
  - Multi-vendor order splitting works
  - Total calculation correct (subtotal + tax + shipping)
  - Out of stock validation
- [ ] Create use_cases/update_order_status.py, cancel_order.py
- [ ] **→ TEST:** Unit tests for each
- [ ] **→ RUN:** `pytest tests/unit/application/use_cases/ -v`

#### 5.3: Infrastructure Layer
- [ ] Create persistence/models/, persistence/repositories/
- [ ] **→ TEST:** Integration tests (test Order + OrderItems saved together)
- [ ] **→ RUN:** `pytest tests/integration/repositories/ -v`
- [ ] Create external/user_service_client.py (verify customer)
- [ ] Create external/product_service_client.py (get product, check inventory)
- [ ] **→ TEST:** Integration tests cho service clients
- [ ] **→ RUN:** `pytest tests/integration/external/ -v`
- [ ] **→ VERIFY:** Can call User Service và Product Service
- [ ] Create messaging/rabbitmq_publisher.py
- [ ] **→ TEST:** Integration test publish OrderCreated event

#### 5.4: API Layer
- [ ] Create api/v1/orders.py (POST create, GET list, GET detail, PATCH status)
- [ ] **→ TEST:** E2E tests - test_orders_api.py
- [ ] **→ RUN:** `pytest tests/e2e/test_orders_api.py -v`
- [ ] **→ VERIFY:**
  - Customer can create order
  - Order total calculated correctly
  - Cannot order out-of-stock products
  - Vendor can see relevant orders only
  - Status updates work correctly

#### 5.5: Integration & Cross-Service Testing
- [ ] **→ RUN ALL TESTS:** `pytest -v --cov=app`
- [ ] **→ MANUAL TEST:** Run service standalone
- [ ] **→ CROSS-SERVICE TEST:**
  - Create order with products from Product Service
  - Verify customer from User Service
  - Verify OrderCreated event published to RabbitMQ
  - Verify Notification Service receives event
- [ ] **→ VERIFY:** Complete order flow works end-to-end

### Step 6: Backend - Notification Service (Simple Architecture)

#### 6.1: Event Consumer & Handlers
- [ ] Create events/consumer.py (RabbitMQ consumer setup, bind queues)
- [ ] Create events/handlers.py
  - [ ] handle_order_created(event) → Send order confirmation email
  - [ ] handle_order_shipped(event) → Send shipping notification
  - [ ] handle_payment_completed(event) → Send payment success email
- [ ] **→ TEST:** Unit tests cho handlers (mock email service)
- [ ] **→ RUN:** `pytest tests/unit/test_handlers.py -v`
- [ ] **→ VERIFY:** Handler logic correct

#### 6.2: Email Service
- [ ] Create services/email_service.py
  - Methods: send_email(to, subject, html_body), render_template(template_name, data)
  - SMTP configuration từ env
- [ ] Create email templates (templates/*.html)
  - order_confirmation.html (order_number, items, total, address)
  - order_shipped.html (tracking info)
  - payment_success.html (payment details)
- [ ] **→ TEST:** Unit tests cho email service (mock SMTP)
- [ ] **→ RUN:** `pytest tests/unit/test_email_service.py -v`
- [ ] **→ VERIFY:** Email rendering works, SMTP called correctly

#### 6.3: Integration Testing
- [ ] **→ INTEGRATION TEST:** Test RabbitMQ consumer
- [ ] **→ RUN:** `pytest tests/integration/test_consumer.py -v`
- [ ] **→ VERIFY:** Can consume messages from RabbitMQ
- [ ] **→ MANUAL TEST:**
  - Run notification service
  - Publish test event to RabbitMQ
  - Verify email sent (check SMTP logs hoặc mailtrap)
- [ ] **→ RUN ALL TESTS:** `pytest -v`
- [ ] Create Dockerfile, run.sh

### Step 7: API Gateway Implementation (2-Tier: Nginx + FastAPI Gateway Service)

#### 7.1: Layer 1 - Nginx Configuration (Entry Point)
- [ ] Create `infra/docker/nginx/nginx.conf`
  - [ ] Configure worker processes, connections
  - [ ] Setup JSON logging format
  - [ ] Enable gzip compression
  - [ ] Define rate limit zones (general: 100r/s, auth: 5r/m)
- [ ] Create `infra/docker/nginx/default.conf`
  - [ ] Define upstream: `api_gateway` (API Gateway Service:8000)
  - [ ] Define upstream: `frontend` (Frontend:3000)
  - [ ] Configure `/` location → proxy to frontend
  - [ ] Configure `/api/v1/auth` → proxy to api_gateway (auth rate limit)
  - [ ] Configure `/api/v1/` → proxy to api_gateway (general rate limit)
  - [ ] Add proxy headers (X-Real-IP, X-Forwarded-For)
  - [ ] Configure client_max_body_size: 10M
- [ ] Create `infra/docker/nginx/Dockerfile`
- [ ] **→ TEST:** Nginx syntax check `nginx -t`
- [ ] **→ VERIFY:** Configuration valid

#### 7.2: Layer 2 - API Gateway Service Setup (FastAPI)
- [ ] Create `infra/gateway/` directory structure
  - [ ] app/ (main application code)
  - [ ] app/middleware/ (auth, logging)
  - [ ] app/routes/ (proxy, composition)
  - [ ] app/services/ (http_client, circuit_breaker, service_registry)
  - [ ] app/models/ (response models)
  - [ ] tests/ (unit, integration tests)
- [ ] Create `app/main.py`
  - [ ] Initialize FastAPI app
  - [ ] Add CORS middleware
  - [ ] Add custom middleware (AuthMiddleware, LoggingMiddleware)
  - [ ] Register routers (proxy, composition)
  - [ ] Setup Prometheus instrumentation
  - [ ] Add health check endpoint
  - [ ] Add global exception handler
- [ ] Create `app/config.py`
  - [ ] JWT settings (secret, algorithm)
  - [ ] Backend service URLs (USER_SERVICE_URL, PRODUCT_SERVICE_URL, ORDER_SERVICE_URL)
  - [ ] Circuit breaker settings (threshold, timeout)
  - [ ] Retry policy settings (max_retries, backoff)
  - [ ] CORS origins
- [ ] Create `pyproject.toml`
  - [ ] Dependencies: fastapi, uvicorn, httpx, pyjwt, pydantic-settings, prometheus-fastapi-instrumentator
- [ ] Create Dockerfile
- [ ] Create run.sh script
- [ ] **→ TEST:** Run `cd infra/gateway && ./run.sh`
- [ ] **→ VERIFY:** Service starts on port 8000, /health returns 200

#### 7.3: Authentication Middleware
- [ ] Create `app/middleware/auth.py`
  - [ ] Define public paths: /auth/login, /auth/register, /products, /health, /metrics, /docs
  - [ ] Implement AuthMiddleware: Extract JWT → Validate → Add user context to request.state → Return 401 if invalid
  - [ ] Implement `require_role()` decorator: Check user_role → Return 403 if not allowed
- [ ] **→ TEST:** Unit tests (valid token, invalid token, expired, missing, public paths, require_role)
- [ ] **→ RUN:** `pytest tests/unit/middleware/test_auth.py -v`

#### 7.4: Logging Middleware
- [ ] Create `app/middleware/logging.py`
  - [ ] Generate correlation ID (UUID)
  - [ ] Log request + response với duration
  - [ ] Add X-Request-ID header
- [ ] **→ TEST:** Unit tests
- [ ] **→ RUN:** `pytest tests/unit/middleware/test_logging.py -v`

#### 7.5: Circuit Breaker & HTTP Client
- [ ] Create `app/services/circuit_breaker.py`
  - [ ] States: CLOSED, OPEN, HALF_OPEN
  - [ ] Logic: can_request(), record_success(), record_failure()
  - [ ] Threshold: 5 failures, Timeout: 30s
- [ ] Create `app/services/http_client.py`
  - [ ] ServiceClient.request() với retry logic (max 3, exponential backoff)
  - [ ] Check circuit breaker trước khi request
  - [ ] Record success/failure
- [ ] **→ TEST:** Unit tests cho circuit breaker và HTTP client
- [ ] **→ RUN:** `pytest tests/unit/services/ -v`

#### 7.6: Proxy Routes to Backend Services
- [ ] Create `app/routes/proxy.py`
  - [ ] Define SERVICE_MAP
  - [ ] Implement proxy endpoints: /auth, /users, /products, /categories, /orders
  - [ ] Apply @require_role decorator cho protected routes
  - [ ] Implement proxy_request(): Forward headers (X-User-*, X-Request-ID) → Call backend → Return response
- [ ] **→ TEST:** E2E tests (proxy routing, user headers, authorization)
- [ ] **→ RUN:** `pytest tests/e2e/test_proxy.py -v`

#### 7.7: API Composition Endpoints
- [ ] Create `app/routes/composition.py`
  - [ ] Implement `/orders/{order_id}/details`: Aggregate Order + Product + User
  - [ ] Handle partial failures
- [ ] **→ TEST:** E2E tests (composition success, failures)
- [ ] **→ RUN:** `pytest tests/e2e/test_composition.py -v`

#### 7.8: Integration & Deployment
- [ ] Update docker-compose.yml: Add api-gateway service (port 8000, depends on backend services)
- [ ] Update docker-compose.yml: Add nginx service (port 80, depends on api-gateway, frontend)
- [ ] Create `.env` với JWT_SECRET_KEY (same for User Service & Gateway)
- [ ] **→ RUN:** `docker-compose up -d api-gateway nginx`
- [ ] **→ VERIFY:**
  - API Gateway: http://localhost:8000/health, /metrics, /docs
  - Nginx: http://localhost/health

#### 7.9: End-to-End Gateway Testing
- [ ] **→ TEST Authentication Flow via Gateway:**
  - [ ] POST http://localhost/api/v1/auth/register → 201
  - [ ] POST http://localhost/api/v1/auth/login → 200 (receive JWT)
  - [ ] GET http://localhost/api/v1/users/me (with JWT) → 200
  - [ ] GET http://localhost/api/v1/users/me (without JWT) → 401
  - [ ] GET http://localhost/api/v1/users/me (invalid JWT) → 401
- [ ] **→ TEST Proxy Routing:**
  - [ ] http://localhost/api/v1/products → Product Service
  - [ ] http://localhost/api/v1/orders → Order Service
  - [ ] http://localhost/api/v1/users → User Service
  - [ ] Verify X-User-* headers forwarded to backend services (check logs)
- [ ] **→ TEST Rate Limiting:**
  - [ ] Spam POST http://localhost/api/v1/auth/login → Eventually 429 Too Many Requests
  - [ ] Normal requests → 200
- [ ] **→ TEST Circuit Breaker:**
  - [ ] Stop một backend service (docker-compose stop product-service)
  - [ ] Make requests → Eventually fail fast (503)
  - [ ] Restart service → Circuit recovers
- [ ] **→ TEST API Composition:**
  - [ ] GET http://localhost/api/v1/orders/{order_id}/details → Aggregated data
  - [ ] Verify combined response has order + customer + product_details
- [ ] **→ VERIFY:** Full 2-tier gateway works end-to-end

### Step 8: Frontend - Next.js App

#### 8.1: Project Setup
- [ ] Initialize Next.js 14+ với TypeScript: `npx create-next-app@latest apps/web`
- [ ] Setup Shadcn/UI: `npx shadcn-ui@latest init`
- [ ] Install components: button, card, input, form, dialog, table, badge, avatar, dropdown-menu, toast
- [ ] Setup Tailwind CSS (tailwind.config.ts)
- [ ] Setup next.config.js (image domains, rewrites)
- [ ] Create folder structure (app/, components/, lib/, types/, store/)
- [ ] Setup .env.local với API URLs: `NEXT_PUBLIC_API_URL=http://localhost/api/v1` (via Nginx)

#### 8.2: Redux Store
- [ ] Create store/index.ts (configureStore, typed hooks: useAppDispatch, useAppSelector)
- [ ] Create store/slices/authSlice.ts
  - [ ] State: user, token, refreshToken, isAuthenticated, isLoading, error
  - [ ] Async thunks: login(), fetchCurrentUser(), logout()
  - [ ] Reducers: setToken(), clearAuth()
  - [ ] Selectors: selectAuth, selectIsAuthenticated, selectUser
- [ ] **→ TEST:** authSlice tests (thunks, reducers, selectors)
- [ ] Create store/slices/cartSlice.ts
  - [ ] State: items (CartItem[])
  - [ ] Reducers: addItem(), removeItem(), updateQuantity(), clearCart()
  - [ ] Selectors: selectCartItems, selectCartTotalPrice, selectCartTotalItems
- [ ] **→ TEST:** cartSlice tests
- [ ] Setup Redux Persist (persist auth + cart to localStorage)
- [ ] Create app/providers.tsx, wrap app/layout.tsx

#### 8.3: API Client Layer
- [ ] Create lib/api/client.ts
  - [ ] Axios instance với baseURL
  - [ ] Request interceptor: Add Authorization header từ Redux store
  - [ ] Response interceptor: Handle 401 → Refresh token logic
- [ ] Create lib/api/auth.ts
  - [ ] Methods: login(), register(), logout(), getCurrentUser(), refreshToken()
  - [ ] Interfaces: LoginRequest, RegisterRequest, AuthResponse, User
- [ ] Create lib/api/products.ts
  - [ ] Methods: getProducts(filters), getProduct(id), createProduct(formData), updateProduct(), deleteProduct()
  - [ ] Interfaces: Product, ProductsResponse, ProductFilters
- [ ] Create lib/api/orders.ts
  - [ ] Methods: createOrder(), getOrders(), getOrder(id), updateOrderStatus()
  - [ ] Interfaces: Order, CreateOrderRequest, OrdersResponse
- [ ] Create types/ (centralized type definitions)

#### 8.4: Components
- [ ] Create components/auth/login-form.tsx
  - [ ] Logic: React Hook Form + Zod validation → dispatch(login()) → Redirect to /dashboard on success
- [ ] Create components/auth/register-form.tsx
- [ ] Create components/products/product-card.tsx
  - [ ] Logic: Display product → Add to Cart button → dispatch(addItem())
- [ ] Create components/products/product-list.tsx
- [ ] Create components/orders/order-card.tsx
- [ ] Create components/layout/ (header, footer, sidebar, navbar)
- [ ] Create components/shared/ (loading, error, pagination)
- [ ] **→ TEST:** Component tests (React Testing Library) for critical components
- [ ] **→ RUN:** `npm test`

#### 8.5: Pages & Routing
- [ ] Create app/(auth)/login/page.tsx, register/page.tsx
- [ ] Create app/(shop)/page.tsx (homepage), products/page.tsx, products/[slug]/page.tsx
- [ ] Create app/(shop)/cart/page.tsx, checkout/page.tsx
- [ ] Create app/(dashboard)/dashboard/page.tsx (customer/vendor dashboard)
- [ ] Create app/(dashboard)/products/ (vendor product management)
- [ ] Create app/(dashboard)/orders/ (order management)
- [ ] **→ VERIFY:** Protected routes redirect to /login if not authenticated

#### 8.6: Integration & E2E Testing
- [ ] **→ MANUAL TEST:** Run `npm run dev`
- [ ] **→ VERIFY Frontend Flows:**
  - User registration, login
  - Browse products
  - Add to cart (Redux state + localStorage)
  - Checkout create order
- [ ] **→ E2E TEST:** (Optional) Playwright tests cho critical flows
- [ ] Create Dockerfile (multi-stage build)

### Step 9: Full System Integration Testing

#### 9.1: Start Infrastructure
- [ ] **→ RUN:** `docker-compose up -d postgres redis rabbitmq minio prometheus grafana nginx`
- [ ] **→ VERIFY:** All infrastructure services healthy
  - PostgreSQL: localhost:5432
  - Redis: localhost:6379
  - RabbitMQ: localhost:15672 (UI)
  - MinIO: localhost:9001 (Console)

#### 9.2: Start Backend Services (Process Mode)
- [ ] **→ RUN:** Terminal 1: `make dev-user`
- [ ] **→ RUN:** Terminal 2: `make dev-product`
- [ ] **→ RUN:** Terminal 3: `make dev-order`
- [ ] **→ RUN:** Terminal 4: `make dev-notification`
- [ ] **→ RUN:** Terminal 5: `cd infra/gateway && ./run.sh` (API Gateway Service)
- [ ] **→ VERIFY:** All services started without errors
- [ ] **→ CHECK:** All /health endpoints return 200
  - User Service: http://localhost:8001/health
  - Product Service: http://localhost:8002/health
  - Order Service: http://localhost:8003/health
  - API Gateway: http://localhost:8000/health

#### 9.3: Start Frontend & Nginx
- [ ] **→ RUN:** Terminal 6: `make dev-frontend`
- [ ] **→ RUN:** Terminal 7: `docker-compose up nginx` (or run nginx locally)
- [ ] **→ VERIFY:** Frontend accessible at http://localhost:3000
- [ ] **→ VERIFY:** Nginx accessible at http://localhost (port 80)

#### 9.4: Test Complete User Flows

**Flow 1: User Registration & Login**
- [ ] **→ TEST:** Register new customer via frontend
- [ ] **→ VERIFY:** User created in database, email sent (notification service)
- [ ] **→ TEST:** Login với new credentials
- [ ] **→ VERIFY:** JWT token received, Redux state updated, redirected to dashboard

**Flow 2: Vendor Creates Product**
- [ ] **→ TEST:** Register vendor account
- [ ] **→ TEST:** Login as vendor
- [ ] **→ TEST:** Create product với images
- [ ] **→ VERIFY:**
  - Product saved in database
  - Images uploaded to MinIO
  - Product appears in product listing
  - ProductCreated event published to RabbitMQ

**Flow 3: Customer Orders Product**
- [ ] **→ TEST:** Login as customer
- [ ] **→ TEST:** Browse products, add to cart
- [ ] **→ VERIFY:** Cart state persists in Redux + localStorage
- [ ] **→ TEST:** Checkout và create order
- [ ] **→ VERIFY:**
  - Order saved in database
  - OrderCreated event published
  - Notification service sends confirmation email
  - Product inventory decreased

**Flow 4: Vendor Manages Order**
- [ ] **→ TEST:** Login as vendor
- [ ] **→ TEST:** View orders containing their products
- [ ] **→ TEST:** Update order status to SHIPPED
- [ ] **→ VERIFY:** 
  - Order status updated
  - OrderShipped event published
  - Customer receives shipping notification email

#### 9.5: Test Cross-Service Communication
- [ ] **→ VERIFY Event Flow:**
  - Publish event to RabbitMQ → Check RabbitMQ UI (queues, messages)
  - Verify Notification Service consumes messages
  - Check email logs
- [ ] **→ VERIFY Service Dependencies:**
  - Order Service can call User Service (verify customer)
  - Order Service can call Product Service (get product info)
  - All HTTP clients work correctly

#### 9.6: Test Monitoring & Observability
- [ ] **→ CHECK:** Prometheus (http://localhost:9090)
  - All services appear in targets
  - Metrics being scraped
- [ ] **→ CHECK:** Grafana (http://localhost:3000)
  - Dashboards showing data
  - Service health metrics
  - Business metrics (orders, revenue)
- [ ] **→ VERIFY:** All /health endpoints healthy
- [ ] **→ VERIFY:** All /metrics endpoints returning data

#### 9.7: Test Nginx (API Gateway)
- [ ] **→ VERIFY:** Frontend accessible via http://localhost (port 80)
- [ ] **→ VERIFY:** API routes proxied: http://localhost/api/v1/*
- [ ] **→ TEST:** Rate limiting (spam requests to /api/v1/auth/login)
- [ ] **→ VERIFY:** Rate limit kicks in (429 Too Many Requests)

#### 9.8: Regression Testing
- [ ] **→ RE-RUN:** All backend service tests: `make test`
- [ ] **→ RE-RUN:** All frontend tests: `cd apps/web && npm test`
- [ ] **→ VERIFY:** All tests still pass after integration
- [ ] **→ DOCUMENT:** Any issues found và fixed

### Step 10: Documentation
- [ ] Create README.md for each service (apps/web/, services/*)
- [ ] Create docs/architecture.md
- [ ] Create docs/api/ documentation
  - [ ] user-service.md
  - [ ] product-service.md
  - [ ] order-service.md
  - [ ] Postman collection (docs/api/postman/collection.json)
- [ ] Create docs/development.md (how to run locally)
- [ ] Create docs/deployment.md (how to deploy)
- [ ] Create docs/troubleshooting.md
- [ ] Generate OpenAPI/Swagger docs for each service
- [ ] Document environment variables
- [ ] Create architecture diagrams

### Step 11: CI/CD (Optional)
- [ ] Create .github/workflows/ci.yml
- [ ] Create .github/workflows/deploy-staging.yml
- [ ] Create .github/workflows/deploy-production.yml
- [ ] Setup automated testing
- [ ] Setup automated deployment

### Step 12: Production Preparation
- [ ] Review security checklist
- [ ] Setup production environment variables
- [ ] Configure CORS properly
- [ ] Enable HTTPS/SSL
- [ ] Setup database backups
- [ ] Configure log aggregation (Loki)
- [ ] Setup monitoring alerts
- [ ] Create docker-compose.prod.yml
- [ ] Load testing
- [ ] Performance optimization

---

## 🎓 Conclusion & Document Summary

File này là **complete specification** để AI agent có thể xây dựng toàn bộ hệ thống e-commerce multi-vendor microservice từ đầu đến cuối.

### 📋 Document Format & Optimization

**Format:** Requirements-driven specification (NOT code templates)  
**Length:** ~6,400 lines  
**Focus:** WHAT to build + HOW it works (logic/flow) + HOW to test

**Optimizations applied:**
- ✅ Minimal code examples (only essential configurations)
- ✅ Requirements + Logic Flow format (Input → Process → Output)
- ✅ Clear step-by-step checklist (9 steps, ~100 sub-items)
- ✅ Cross-reference guide (know where to look)
- ✅ Progress tracking template (report after each item)
- ❌ Removed: Detailed Python/TypeScript implementations
- ❌ Removed: Duplicate information across sections
- ❌ Removed: Unnecessary technology comparisons 

### ✅ Những gì đã được định nghĩa đầy đủ:

**Frontend (Next.js + Shadcn/UI + Tailwind CSS + Redux Toolkit):**
- ✅ Project structure với App Router
- ✅ Component architecture
- ✅ API client với Axios + interceptors
- ✅ State management với Redux Toolkit + React Redux
- ✅ State persistence với Redux Persist
- ✅ Async thunks cho API calls
- ✅ Form handling với React Hook Form + Zod
- ✅ UI components từ Shadcn/UI
- ✅ Authentication flow với Redux slices
- ✅ Shopping cart implementation với Redux
- ✅ Dockerfile multi-stage build

**Backend Microservices (FastAPI + Python + DDD):**
- ✅ 4 services: User, Product, Order, Notification
- ✅ **Domain-Driven Design (DDD) architecture:**
  - ✅ Domain Layer: Entities, Value Objects, Domain Services, Repository Interfaces
  - ✅ Application Layer: Use Cases, Commands/Results, Application Services
  - ✅ Infrastructure Layer: Repository Implementations, Messaging, Security, Cache
  - ✅ API Layer: FastAPI routers, Request/Response DTOs
  - ✅ Complete examples cho mọi DDD concepts
- ✅ Database schemas (PostgreSQL) với ER Diagram trực quan
- ✅ Cross-service relationships visualization
- ✅ API endpoints chi tiết với request/response examples
- ✅ JWT Authentication & Authorization (RBAC)
- ✅ Event-driven communication (RabbitMQ) với Domain Events
- ✅ File storage (MinIO)
- ✅ Prometheus metrics & health checks
- ✅ Unit tests, Integration tests, E2E tests (DDD layers)

**Infrastructure:**
- ✅ **2-Tier API Gateway:**
  - Layer 1: Nginx (SSL, rate limiting, static files)
  - Layer 2: FastAPI Gateway Service (auth, routing, circuit breaker, API composition)
- ✅ Docker Compose full stack
- ✅ Prometheus + Grafana monitoring
- ✅ Database migrations với Alembic
- ✅ Scripts for deployment, backup, restore
- ✅ CI/CD workflows (GitHub Actions)

**Documentation:**
- ✅ Complete project structure (`apps/`, `services/`, `infra/`, `scripts/`, `docs/`, `shared/`)
- ✅ Tech stack documentation
- ✅ Architecture diagrams
- ✅ Implementation checklist (12 steps chi tiết)
- ✅ Security requirements
- ✅ Error handling patterns
- ✅ Testing strategies

### 🚀 Cách sử dụng với AI Agent:

**Step-by-step:**
1. **Đưa file này cho AI agent**
2. **Agent đọc "How AI Agent Should Use This File" section** (hiểu workflow)
3. **Agent đọc "Executive Summary"** (hiểu big picture)
4. **Agent bắt đầu Implementation Checklist Step 1**
5. **Agent làm TỪNG ITEM trong checklist:**
   - Read requirements
   - Generate code
   - Write tests
   - Run tests
   - Verify
   - Check off: `- [x]`
   - Report progress
6. **Agent proceed Step 2 → Step 9**
7. **Agent report overall progress** sau mỗi major step

**Implementation order:**
- Steps 1-2: Infrastructure & setup
- Steps 3-6: Backend services (DDD architecture)
- Step 7: API Gateway (2-tier: Nginx + FastAPI)
- Step 8: Frontend (Next.js + Redux)
- Step 9: Full system integration testing

**Key principle:**
✅ **CHECKLIST-DRIVEN:** Làm theo checklist, check off từng item, không tự ý sửa đổi thứ tự

### 📊 Scope của hệ thống:

**Tính năng đầy đủ:**
- 🛍️ Multi-vendor marketplace
- 👥 User authentication (Customer, Vendor, Admin)
- 📦 Product management với categories
- 🛒 Shopping cart & checkout
- 📝 Order management
- 📧 Email notifications
- 💾 File upload (images)
- 📊 Admin dashboard
- 🔍 Product search & filters
- 📈 Analytics & monitoring

**Production-ready:**
- 🔐 Security (JWT, CORS, Rate limiting, HTTPS)
- 🌐 2-Tier API Gateway (Nginx + FastAPI)
- 🔄 Circuit breaker & retry logic
- 🐳 Docker containerization
- 📊 Monitoring (Prometheus + Grafana)
- 📝 Centralized logging với correlation IDs
- 🧪 Testing (Unit + Integration + E2E)
- 🚀 CI/CD pipeline
- 📖 Complete documentation

### 💡 Kết luận:

Đây là một **enterprise-grade specification** với:

### 📐 **Architecture & Design:**
- **Modern tech stack**: Next.js 14, Redux Toolkit, FastAPI, PostgreSQL, RabbitMQ, Redis, MinIO, Nginx
- **Architecture patterns**: 
  - ✅ Microservices Architecture
  - ✅ **2-Tier API Gateway** (Nginx + FastAPI Gateway Service)
  - ✅ **Domain-Driven Design (DDD)** - 4 layers rõ ràng
  - ✅ Event-Driven Architecture
  - ✅ Circuit Breaker & Retry patterns
  - ✅ Repository Pattern
  - ✅ Clean Architecture principles
- **Database:**
  - ✅ **ER Diagram trực quan** với relationships visualization
  - ✅ Cross-service references explained
  - ✅ SQL schemas đầy đủ

### 📝 **Documentation Focus:**
- **Business Requirements** - WHAT to build, not HOW
- **Data Flow** - Input/Output cho mọi functions
- **Business Logic** - Requirements rõ ràng (validation, calculations, state transitions)
- **API Contracts** - Request/Response formats, status codes
- **Domain Models** - Entities, Value Objects, Aggregates (requirements, not code)
- **Testing Requirements** - Test cases chi tiết by layer

### 🧪 **Testing-Driven Development:**
- **Test Structure** rõ ràng: unit/ → integration/ → e2e/
- **Test After Each Task**: Code → Test → Run → Verify → Proceed
- **Test Coverage Requirements**: Domain 90%, VOs 95%, Use Cases 85%, Repositories 80%, APIs 75%
- **Regression Testing**: Re-test related flows after changes
- **Cross-Service Testing**: Verify service dependencies
- **Manual Testing**: Checklist cho mọi component
- **TDD Workflow**: Red → Green → Refactor

### 💻 **Coding Guidelines:**
- **Python**: Type hints, docstrings, DDD layers, async/await
- **TypeScript**: Explicit types, no `any`, functional components
- **DDD Rules**: Domain pure, dependencies inward, repository pattern
- **Error Handling**: Proper exceptions by layer
- **Code Quality Gates**: Type check, linting, formatting, coverage

### 🚀 **Development Workflow:**
- **Process Mode**: run.sh scripts cho mỗi service (detailed)
- **Container Mode**: docker-compose full stack
- **Makefile**: 40+ commands (install, dev, test, migrate, clean)
- **Helper Scripts**: tmux multi-window, stop-dev
- **Testing Commands**: By layer, by service, with coverage

### ✅ **Implementation Checklist:**
- **9 Steps** chi tiết với sub-steps:
  1. Project Setup
  2. Infrastructure Setup
  3. User Service (DDD)
  4. Product Service (DDD)
  5. Order Service (DDD)
  6. Notification Service
  7. **API Gateway (2-Tier: Nginx + FastAPI)**
  8. Frontend (Next.js + Redux)
  9. Full System Integration Testing
- **Test sau mỗi component** với verification points
- **Cross-service testing** enforced
- **Requirements + Logic Flow** - Không quá nhiều code details

**AI agent có thể sử dụng file này để:**
1. ✅ Hiểu **big picture** qua Executive Summary
2. ✅ Follow **9-step checklist** (không cần đoán thứ tự)
3. ✅ Generate **production-quality code** từ requirements
4. ✅ **Test continuously** với clear verification points
5. ✅ **Track progress** và report sau mỗi item
6. ✅ **Cross-reference** sections khi cần (DB Schema, API, DDD patterns)
7. ✅ Build **complete system** end-to-end

**~6,400 lines** optimized for AI agent productivity:
- ✅ Clear structure (Table of Contents organized by purpose)
- ✅ Requirements-focused (WHAT + HOW, not detailed code)
- ✅ Checklist-driven workflow (làm lần lượt, check off từng item)
- ✅ Progress tracking template (report format)
- ✅ Cross-reference guide (know where to look)
- ✅ Testing enforced (test after each component)

**Kết quả:** AI agent có thể build toàn bộ hệ thống chỉ với file này! 🎯
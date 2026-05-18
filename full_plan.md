
# PROJECT PLAN
# ĐỒ ÁN KỸ THUẬT LẬP TRÌNH TRONG PHÂN TÍCH DỮ LIỆU
# HỆ THỐNG PHÂN TÍCH & SO SÁNH LINH KIỆN MÁY TÍNH
# Flask + SQL Server + Web Crawling + Data Analytics

---

# 1. GIỚI THIỆU DỰ ÁN

## Tên dự án
Computer Hardware Analytics Platform

hoặc

PC Hardware Price Intelligence System

---

# 2. MỤC TIÊU DỰ ÁN

Xây dựng hệ thống:
- Crawl dữ liệu linh kiện máy tính từ nhiều website
- Phân tích dữ liệu sản phẩm
- So sánh hiệu năng phần cứng
- Theo dõi biến động giá
- Tìm kiếm thông minh
- Recommendation system
- Dashboard analytics
- Full-text search
- Compare hardware system

Công nghệ:
- Flask
- SQL Server
- SQLAlchemy
- Requests
- BeautifulSoup
- API Crawling
- Data Analysis
- Scheduler
- Multi-threading
- ETL Pipeline

---

# 3. CÁC WEBSITE DỰ KIẾN CRAWL

## Ưu tiên API-based crawling

### GearVN
- Có API products.json
- Crawl rất ổn định
- Dữ liệu đầy đủ

### Phong Vũ
- HTML crawl
- Có thể có internal API

### An Phát PC
### HACOM
### CellphoneS
### MemoryZone
### TNC Store
### XTMobile
### FPT Shop
### NguyenCongPC

---

# 4. CÁC NHÓM DỮ LIỆU CẦN CRAWL

## CPU
- Intel
- AMD
- Core
- Thread
- Clock
- Socket
- Benchmark

## GPU
- NVIDIA
- AMD
- Intel ARC
- VRAM
- CUDA Core
- FPS benchmark

## RAM
- Capacity
- Bus speed
- DDR generation

## SSD / HDD
- Read speed
- Write speed
- NAND type

## Monitor
- Resolution
- Refresh rate
- Panel type

## Laptop
- CPU
- GPU
- RAM
- SSD
- Display

---

# 5. CHỨC NĂNG CHÍNH WEBSITE

## 5.1 SEARCH SYSTEM
- Full-text search
- Semantic search
- Fuzzy search
- Filter search
- Search suggestion
- Autocomplete

## 5.2 COMPARE SYSTEM
- Compare specs
- Compare benchmark
- Compare price
- Compare value
- Compare charts

## 5.3 PRICE TRACKING
- Price history
- Lowest price
- Average price
- Price graph

## 5.4 ANALYTICS DASHBOARD
- Brand analytics
- Product analytics
- Market trend
- Best value hardware

## 5.5 RECOMMENDATION SYSTEM
- Gaming build
- Office build
- AI build
- Rendering build

## 5.6 HARDWARE RANKING
- Top GPU
- Top CPU
- Top SSD
- Top Laptop

---

# 6. KIẾN TRÚC HỆ THỐNG

## Backend Architecture
- Flask Blueprint
- Service Layer
- Repository Pattern
- DTO
- Utility Layer

## Data Pipeline
Crawler
→ Raw Data
→ Normalize
→ Clean
→ Save DB
→ Analytics
→ Search Index

## ETL Pipeline
- Extract
- Transform
- Load

---

# 7. REFRACTOR FILE STRUCTURE

## Current Problems
- Chỉ focus GPU
- Model chưa generic
- Chưa scalable
- Chưa có scheduler
- Route còn trống

---

# 8. ĐỀ XUẤT FILE STRUCTURE MỚI

```txt
DoAnKTLTPTDL
│
├── app
│   ├── config
│   ├── extensions
│   ├── models
│   ├── repositories
│   ├── services
│   ├── crawlers
│   ├── routes
│   ├── templates
│   ├── static
│   ├── utils
│   └── scheduler
│
├── scripts
├── tests
├── requirements.txt
├── .env
└── run.py
```

---

# 9. DATABASE DESIGN

## 9.1 PRODUCTS TABLE
- product_id
- source_id
- category_id
- brand_id
- product_name
- current_price
- compare_price
- stock
- image_url
- product_url

## 9.2 CATEGORY TABLE
- CPU
- GPU
- RAM
- SSD
- Monitor
- Laptop

## 9.3 PRODUCT_SPEC TABLE
- spec_key
- spec_value

## 9.4 PRICE_HISTORY TABLE
- old_price
- new_price
- changed_at

## 9.5 BENCHMARK TABLE
- benchmark_score
- fps_1080p
- fps_1440p
- fps_4k

---

# 10. SEARCH ENGINE

## SQL Server Full Text Search
- CONTAINS
- FREETEXT

## Search Ranking
- relevance
- popularity
- benchmark

---

# 11. CRAWLER SYSTEM

## API crawler
- GearVN API
- Internal APIs

## HTML crawler
- BeautifulSoup
- requests

## Multi-threading
- ThreadPoolExecutor

## Retry System
- exponential backoff

## User-Agent Rotation

## Rate Limit

## Scheduler
- APScheduler

---

# 12. DATA NORMALIZATION

## Chuẩn hóa:
- Tên sản phẩm
- Giá
- Benchmark
- Specs

Ví dụ:
RTX4070
RTX-4070
RTX 4070

→ Normalize:
RTX 4070

---

# 13. BENCHMARK DATA

Nguồn:
- TechPowerUp
- PassMark
- Tom's Hardware
- NotebookCheck

---

# 14. ANALYTICS

## Analytics Features
- Giá GPU tăng mạnh
- SSD giảm giá
- Top best value
- Brand phổ biến

---

# 15. FRONTEND PAGES

## Home Page
- Search bar
- Trending products

## Product Detail
- Specs
- Price graph
- Compare button

## Compare Page
- Compare table
- Compare chart

## Analytics Page
- Dashboard
- Charts

---

# 16. REST API DESIGN

## APIs
/api/products
/api/search
/api/compare
/api/analytics

---

# 17. SQL SERVER OPTIMIZATION

## Indexes
- product_name
- brand
- category
- current_price

## Full-text Index

---

# 18. LOGGING SYSTEM

## Logging
- crawler logs
- error logs
- scheduler logs

---

# 19. ERROR HANDLING

Handle:
- timeout
- blocked request
- invalid JSON
- DB errors

---

# 20. TESTING

## Unit Test
- crawler test
- search test
- compare test

---

# 21. REQUIREMENTS.TXT

```txt
Flask
Flask-SQLAlchemy
Flask-Migrate
pyodbc
requests
beautifulsoup4
lxml
python-dotenv
APScheduler
pandas
numpy
matplotlib
scikit-learn
rapidfuzz
fake-useragent
tenacity
```

---

# 22. AI FEATURES (OPTIONAL)

## Recommendation AI
- gaming build
- AI build
- office build

## Semantic Search
- sentence-transformers

---

# 23. MACHINE LEARNING FEATURES

## Price Prediction
- GPU price trend
- SSD trend

## Recommendation System
- Collaborative filtering

---

# 24. SECURITY

## Security
- SQL Injection prevention
- XSS prevention
- CSRF protection

---

# 25. PERFORMANCE OPTIMIZATION

## Cache
- Redis optional

## Pagination
- search results pagination

---

# 26. ROADMAP

## PHASE 1
- Flask setup
- SQL Server setup
- Base models

## PHASE 2
- Multi-source crawler

## PHASE 3
- Search system

## PHASE 4
- Compare system

## PHASE 5
- Analytics dashboard

## PHASE 6
- AI recommendation

---

# 27. ĐỀ XUẤT CÔNG NGHỆ

| Purpose | Technology |
|---|---|
| Backend | Flask |
| ORM | SQLAlchemy |
| Database | SQL Server |
| Scheduler | APScheduler |
| Crawling | requests + bs4 |
| Analytics | pandas |
| ML | scikit-learn |

---

# 28. ĐỀ XUẤT NÂNG CẤP TƯƠNG LAI

## Future
- FastAPI migration
- Elasticsearch
- Docker
- Kubernetes
- RabbitMQ
- Celery

---

# 29. HƯỚNG TRIỂN KHAI SEARCH

## SQL LIKE Search
WHERE product_name LIKE '%RTX%'

## Full-text search
CONTAINS(product_name, 'RTX')

---

# 30. HƯỚNG TRIỂN KHAI COMPARE

## Compare Logic
value_score = benchmark_score / price

---

# 31. DATA CLEANING

## Remove
- duplicate products
- invalid prices
- broken products

---

# 32. PROJECT GOAL CUỐI CÙNG

Hệ thống hoàn chỉnh có thể:
- Crawl hàng chục nghìn sản phẩm
- Search thông minh
- Compare hardware
- Theo dõi giá
- Analytics dashboard
- Benchmark ranking

---

# 33. ĐỊNH HƯỚNG BÁO CÁO ĐỒ ÁN

## Chương 1
Giới thiệu

## Chương 2
Phân tích hệ thống

## Chương 3
Thiết kế database

## Chương 4
Crawler architecture

## Chương 5
Search engine

## Chương 6
Analytics

## Chương 7
Kết quả thực nghiệm

---

# 34. PROMPT TEMPLATE CHO AI AGENT

Bạn là senior software engineer.

Hãy refactor toàn bộ project Flask crawling hardware analytics theo structure sau:

- clean architecture
- scalable crawler
- SQLAlchemy models
- Flask Blueprint
- repository pattern
- service layer
- SQL Server support
- production-ready
- logging
- retry system
- scheduler
- REST API
- search engine
- compare system

Không phá vỡ logic cũ.
Refactor từng bước.
Viết code đầy đủ.

---

# 35. MODULE ƯU TIÊN

1. Product model
2. Generic crawler
3. Search service
4. Compare service
5. Price history
6. Scheduler
7. Analytics

---

# 36. GỢI Ý CHẤM ĐIỂM ĐỒ ÁN

Project mạnh ở:
- Data crawling
- Data analytics
- Search system
- Compare hardware
- SQL optimization
- Visualization
- Clean architecture

---

# 37. KẾT LUẬN

Đây là project mạnh cho:
- kỹ thuật lập trình
- phân tích dữ liệu
- web crawling
- database system

Có thể scale thành:
- startup/tool thật
- benchmark platform
- AI recommendation system
- portfolio backend/data engineering

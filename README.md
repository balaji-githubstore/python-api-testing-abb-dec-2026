# Python API Testing - Branch Guide

Welcome to the **python-api-testing-abb-dec-2026** repository! This project demonstrates multiple approaches to API testing using Python. Each branch showcases a different testing methodology and framework approach.

## 📋 Repository Branches Overview

### 1. **api-project** Branch
**Purpose:** Foundation project demonstrating basic Python API testing concepts

**Structure:**
- `demo0-python/` - Python basics and fundamentals
- `demo1_petstore_api/` - Petstore API testing examples
- `demo2_github_api/` - GitHub API integration testing
- `demo3_reqres_api/` - ReqRes API testing
- `demo4_postman_api/` - Postman API testing workflows
- `data/` - Test data and fixtures
- `.vscode/` - VS Code workspace configuration

**Key Features:**
- Introductory level API testing
- Multiple real-world API examples (Petstore, GitHub, ReqRes, Postman)
- Lightweight structure without heavy framework dependencies
- Suitable for beginners and learning purposes

**Use Case:** Start here if you're new to API testing or want to understand basic API testing patterns.

---

### 2. **framework** Branch
**Purpose:** Complete testing framework with organized structure and utilities

**Structure:**
- `config/` - Configuration management and environment settings
- `data/` - Test data, fixtures, and test datasets
- `models/` - Data models and request/response objects
- `pytest.ini` - Pytest configuration file
- `requirements.txt` - Framework dependencies

**Technologies:**
- **pytest** (9.2.0) - Testing framework
- **requests** (2.34.2) - HTTP client library
- **pytest-html** (4.2.0) - HTML reporting
- **pytest-metadata** (3.1.1) - Test metadata
- **jsonschema** (4.26.0) - JSON validation
- **dacite** (1.9.3) - Data class utilities
- **assertpy** (2.36.1) - Fluent assertions

**Key Features:**
- Structured testing framework with modular architecture
- Configuration management for different environments
- Data models for API request/response handling
- HTML test reporting capabilities
- Schema validation support
- Organized project structure for maintainability

**Use Case:** Use this branch for a production-ready testing framework with best practices and scalability.

---

### 3. **pytest-framework** Branch
**Purpose:** Specialized pytest-focused testing implementation with enhanced configuration

**Structure:**
- Same modular structure as `framework` branch
- `config/` - Environment and pytest configurations
- `data/` - Test data and fixtures
- `models/` - API models and data classes
- `pytest.ini` - Advanced pytest configuration

**Technologies:**
- Same dependencies as `framework` branch
- Emphasis on pytest best practices
- Plugins for HTML reporting and metadata

**Key Features:**
- Pytest-optimized testing patterns
- Advanced fixture usage
- Parameterized testing examples
- Enhanced test reporting
- Better test discovery and organization
- Pytest plugin integration

**Use Case:** Choose this branch if you prefer pytest-centric approach with advanced features like fixtures, parameterization, and plugins.

---

### 4. **robotframework** Branch
**Purpose:** Keyword-driven testing approach using Robot Framework

**Structure:**
- `.github/` - GitHub Actions CI/CD workflows
- `files/` - Supporting files and utilities
- `resources/` - Robot Framework resource files and keyword libraries
- `tests/` - Robot Framework test suites (`.robot` files)
- `results/` - Test execution results and reports
- `requirements.txt` - Framework dependencies

**Technologies:**
- **robotframework** (7.5.1) - Keyword-driven testing framework
- **robotframework-requests** (0.9.7) - HTTP library for Robot Framework
- **requests** (2.34.2) - Underlying HTTP client

**Key Features:**
- Keyword-driven, behavior-driven approach
- Human-readable test cases in natural language
- Reusable keyword libraries
- Built-in reporting and logging
- Suitable for non-technical stakeholders
- CI/CD integration with GitHub Actions
- Comprehensive test results storage

**Use Case:** Use this branch if you need BDD-style testing or want non-programmers to write tests.

---

## 🎯 Choosing the Right Branch

| Need | Branch | Why |
|------|--------|-----|
| **Learning & Basics** | `api-project` | Simple examples, easy to understand |
| **Scalable Framework** | `framework` | Well-organized, production-ready |
| **Pytest Focus** | `pytest-framework` | Advanced pytest features and patterns |
| **BDD/Non-Technical** | `robotframework` | Human-readable, keyword-driven approach |

---

## 🚀 Getting Started

### Common Setup Steps (All Branches)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/balaji-githubstore/python-api-testing-abb-dec-2026.git
   cd python-api-testing-abb-dec-2026
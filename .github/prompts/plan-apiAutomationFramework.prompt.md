# Plan: End-to-End API Automation Framework (Robot Framework)

## TL;DR
Build a scalable API automation framework using Robot Framework's requests library with:
- **Layered keyword architecture**: Generic HTTP layer + business-specific keywords
- **Multi-tier organization**: Endpoints grouped by features, with smoke/regression/integration classifications
- **Configuration management**: YAML/JSON config files for environments (dev/staging/prod) with environment variable overrides
- **Bearer token authentication** support with token refresh flows
- **Data-driven testing** with CSV/JSON fixtures + database fixtures for setup/teardown
- **Rich reporting**: HTML reports + API request/response logs + OpenAPI documentation generation
- **Professional structure**: Following Robot Framework best practices with clear separation of concerns

---

## Implementation Steps

### **Phase 1: Foundation & Project Structure** (Days 1-2)
*Establish project skeleton and core configuration*

1. **Create directory structure**
   - `tests/` — Test suites organized by feature/endpoint
   - `keywords/` — Reusable keyword libraries (generic HTTP + business logic)
   - `resources/` — Resource files for variables, test data, shared settings
   - `data/` — Test data files (CSV, JSON, SQL fixtures)
   - `config/` — Environment configurations (dev, staging, prod)
   - `reports/` — Output directory for test reports
   - `utilities/` — Helper scripts (data generators, API validators, logging setup)

2. **Create robot.toml configuration**
   - Define RobotCode/RF settings
   - Set default profile, paths, and output settings
   - Configure test discovery patterns
   - Set up parallel execution settings (if needed)

3. **Create environment configuration system**
   - `config/base.yaml` — Common settings (API version, timeout defaults, headers)
   - `config/dev.yaml`, `config/staging.yaml`, `config/prod.yaml` — Environment-specific endpoints, credentials
   - `config/loader.py` — Python utility to load and merge configs with environment variable overrides
   - Support `.env` file injection for sensitive data (tokens, API keys)

4. **Set up logging and reporting infrastructure**
   - Configure Robot Framework's built-in HTML reporting
   - Add custom listeners for API request/response capture
   - Create log template for structured output

**Verification**: Confirm directory structure exists and robot.toml is valid via `robot --help`

---

### **Phase 2: Generic HTTP Keyword Library** (Days 3-4)
*Build the low-level, reusable HTTP operations layer*

Create `keywords/APIKeywords.robot` with generic HTTP operations:

**Core Keywords (leveraging robotframework-requests)**
- `Make GET Request` — Execute GET with dynamic headers, query params, assertion helpers
- `Make POST Request` — Execute POST with body (JSON/XML), content-type handling
- `Make PUT Request` — Full resource updates
- `Make PATCH Request` — Partial updates
- `Make DELETE Request` — Delete operations
- `Make Request With Bearer Token` — Auth wrapper for all methods
- `Refresh Bearer Token` — Re-authenticate and cache new token
- `Validate Response Status` — Assert HTTP status codes
- `Validate Response Body` — JSON schema validation, XPath, or field-level assertions
- `Extract Response Field` — Grab values for chaining requests
- `Compare Response With Expected` — Fuzzy comparison (ignore timestamps, etc.)

**Advanced Keywords**
- `Make Paginated Request` — Handle pagination, fetch all pages automatically
- `Make Concurrent Requests` — Parallel API calls (using threading)
- `Retry Request Until Success` — Exponential backoff for flaky endpoints

**Documentation**: Each keyword includes examples, error handling, and when to use vs. avoid

**Verification**: Run smoke test file validating all keywords execute without errors

---

### **Phase 3: Business-Specific Keyword Library** (Days 5-6)
*Layer high-level workflows on top of generic keywords*

Create feature-specific keyword files in `keywords/`:
- `keywords/UserManagementKeywords.robot` — User CRUD operations
- `keywords/AuthenticationKeywords.robot` — Login/logout/token refresh flows
- `keywords/OrderManagementKeywords.robot` — Order workflows (place, update, cancel)
- `keywords/CommonKeywords.robot` — Shared utilities (setup/teardown, data cleanup)

**Example Structure**:
```
Create New User
    [Arguments]    ${user_data}
    [Documentation]    Creates a user via POST, validates response, returns user ID
    ${response}=    Make POST Request    /users    ${user_data}
    Validate Response Status    ${response}    201
    ${user_id}=    Extract Response Field    ${response}    $.id
    [Return]    ${user_id}

Delete User After Test
    [Arguments]    ${user_id}
    [Documentation]    Cleanup: removes user, asserts 204 success
    ${response}=    Make DELETE Request    /users/${user_id}
    Validate Response Status    ${response}    204
```

**Verification**: Validate keyword libraries compile with no undefined keywords

---

### **Phase 4: Test Organization & Suite Structure** (Days 7-9)
*Build the test suites using hierarchical organization*

**Directory structure**:
```
tests/
├── smoke/                          # Quick sanity checks
│   ├── AuthenticationTests.robot
│   ├── BasicCRUDTests.robot
│   └── HealthCheckTests.robot
├── regression/                     # Full feature coverage
│   ├── users/
│   │   ├── UserCreation.robot
│   │   ├── UserUpdate.robot
│   │   └── UserDeletion.robot
│   ├── orders/
│   │   ├── OrderPlacement.robot
│   │   └── OrderCancellation.robot
│   └── auth/
│       └── TokenRefreshFlow.robot
└── integration/                    # Cross-system workflows
    ├── UserRegistrationAndOrder.robot
    └── EndToEndCheckout.robot
```

**Test file structure** (example):
```robot
*** Settings ***
Documentation    User CRUD test suite for regression testing
Resource         ../../resources/CommonSettings.robot
Resource         ../../keywords/APIKeywords.robot
Resource         ../../keywords/UserManagementKeywords.robot

Suite Setup      Setup Test Environment
Suite Teardown   Teardown Test Environment
Test Setup       Reset API State

*** Test Cases ***
Create New User Successfully
    [Tags]    regression    user_creation    smoke
    [Documentation]    Verify user creation returns 201 and correct data
    ${user_id}=    Create New User    ${valid_user_data}
    Should Not Be Empty    ${user_id}
    [Teardown]    Delete User After Test    ${user_id}

Create User With Invalid Email
    [Tags]    regression    user_creation    negative
    [Documentation]    Verify 400 error for invalid email format
    ${response}=    Make POST Request    /users    ${invalid_email_data}
    Validate Response Status    ${response}    400
    Validate Response Body Contains    ${response}    email validation error
```

**Verification**: Confirm test discovery works: `robot --dryrun tests/`

---

### **Phase 5: Configuration & Data Management** (Days 10-11)
*Implement environment switching and test data strategy*

1. **Environment configuration system**
   - `config/loader.py` — Python module to:
     - Load YAML config files based on environment (dev/staging/prod)
     - Override with environment variables (`API_BASE_URL`, `API_TOKEN`, etc.)
     - Provide config to Robot Framework tests
   - Create `resources/EnvironmentConfig.robot` — Bridge config to RF
   - Example usage in tests:
     ```robot
     ${API_BASE_URL}=    Get Config Value    api.base_url
     ${API_TOKEN}=       Get Config Value    api.token    # From env vars if set
     ```

2. **Test data management**
   - `data/users.csv` — User fixtures (ID, name, email, role for parameterized tests)
   - `data/api_payloads.json` — Reusable request bodies
   - `data/fixtures.sql` — Database seed scripts for setup/teardown
   - `keywords/DataManagementKeywords.robot` — Keywords to:
     - Load CSV test data
     - Execute SQL fixtures
     - Generate randomized test data
     - Clean up test data after runs

3. **Bearer token caching system**
   - Store authenticated token in test suite variable
   - Implement automatic refresh on 401 response
   - Secure credential handling (don't log sensitive data)

**Verification**: Test config loading with multiple environments, verify data files parse correctly

---

### **Phase 6: Utilities & Infrastructure** (Days 12-13)
*Build supporting tools for quality and maintainability*

1. **API Response Validators** (`utilities/api_validators.py`)
   - JSON schema validation (using `jsonschema` library)
   - Response time assertions
   - Header validation
   - Integration with custom RF keywords

2. **Custom Logging & Reporting** (`utilities/listeners.py`)
   - Capture full HTTP request/response in logs (scrub sensitive data)
   - Custom report generator with API documentation
   - Failure screenshots/state capture

3. **Data Generators** (`utilities/data_generators.py`)
   - Generate realistic test data (names, emails, phone numbers)
   - Avoid conflicts with existing data

4. **Dependencies Update**
   - Add to `requirements.txt`: `jsonschema`, `pyyaml`, `python-dotenv`
   - Lock dependency versions

**Verification**: Import utilities in test keywords, confirm no missing dependencies

---

### **Phase 7: Initial Test Implementation & Validation** (Days 14-16)
*Write first complete test suite to validate framework end-to-end*

1. **Create authentication flow tests**
   - Login and get bearer token
   - Cache token for suite
   - Refresh token on 401

2. **Create basic CRUD tests for 1-2 endpoints**
   - User creation (POST) → extract ID
   - User retrieval (GET) with extracted ID
   - User update (PUT)
   - User deletion (DELETE)
   - Verify status codes and response shapes

3. **Data-driven parameterized tests**
   - Load test data from CSV
   - Run same test against multiple data sets
   - Example: Create users with 5 different valid email formats

4. **Negative/error case tests**
   - Invalid input validation (400)
   - Unauthorized access (401)
   - Not found errors (404)
   - Server errors (5xx) with retry logic

**Verification**: 
- Run full test suite: `robot tests/smoke/`
- Validate HTML report generation
- Confirm test data cleanup worked

---

### **Phase 8: Documentation & Best Practices** (Days 17-18)
*Make framework maintainable and onboardable*

1. **Create README.md**
   - Project overview and architecture diagram (Mermaid)
   - Setup instructions
   - Running tests locally vs. CI/CD
   - Configuration guide
   - Adding new tests walkthrough

2. **Create FRAMEWORK.md**
   - Architecture overview (layers: Generic → Business → Test Suites)
   - Keyword library usage patterns
   - When to add new keywords vs. inline code
   - Common test patterns (login → test → logout)
   - Troubleshooting guide

3. **Add code comments and keyword documentation**
   - Every keyword has [Documentation] with examples
   - Complex test cases have clear comments

4. **Create template files**
   - `tests/_template_test_suite.robot` — Template for new test suites
   - `keywords/_template_keywords.robot` — Template for new keyword libraries

**Verification**: Review documentation for completeness, test README instructions on fresh machine

---

### **Phase 9: CI/CD Integration (Optional)** (Days 19-20)
*Set up automated test execution in pipeline*

1. **Create GitHub Actions workflow** (`.github/workflows/api-tests.yml`)
   - Trigger on: push to main/develop, manual dispatch, schedule (nightly)
   - Run tests in parallel against different environments
   - Generate and publish test reports

2. **Alternative: Jenkins/Azure Pipelines** (if internal CI/CD)
   - Create Jenkinsfile or pipeline YAML
   - Integrate with ABB's CI/CD infrastructure

3. **Failure notifications**
   - Slack notification on test failures
   - Email summary reports

**Verification**: Trigger CI/CD pipeline, confirm tests run and reports publish

---

## Relevant Files to Create/Modify

**Core project files**:
- `robot.toml` — RobotCode configuration
- `requirements.txt` — Add `jsonschema`, `pyyaml`, `python-dotenv`

**Configuration**:
- `config/base.yaml` — Base configuration
- `config/dev.yaml`, `config/staging.yaml`, `config/prod.yaml` — Environment configs
- `config/loader.py` — Configuration loading utility

**Keyword Libraries**:
- `keywords/APIKeywords.robot` — Generic HTTP layer (foundation)
- `keywords/AuthenticationKeywords.robot` — Auth flows
- `keywords/UserManagementKeywords.robot` — User CRUD (example feature)
- `keywords/DataManagementKeywords.robot` — Test data utilities

**Resources**:
- `resources/CommonSettings.robot` — Shared imports, variables, settings
- `resources/EnvironmentConfig.robot` — Config bridge to RF tests

**Test Suites**:
- `tests/smoke/AuthenticationTests.robot` — Smoke tests
- `tests/regression/users/UserCreation.robot` — Full CRUD tests (example)
- `tests/integration/EndToEndFlow.robot` — Integration workflows

**Utilities**:
- `utilities/api_validators.py` — JSON schema + response validation
- `utilities/listeners.py` — Custom reporting
- `utilities/data_generators.py` — Test data generation

**Test Data**:
- `data/users.csv` — User fixtures
- `data/api_payloads.json` — Request body templates
- `data/fixtures.sql` — Database seed scripts

**Documentation**:
- `README.md` — Project overview and setup
- `FRAMEWORK.md` — Architecture and patterns guide
- `.github/workflows/api-tests.yml` — CI/CD pipeline (optional, Phase 9)

---

## Verification Strategy

**Automated Checks**:
1. ✅ Syntax validation: `robot --dryrun tests/` (no undefined keywords)
2. ✅ Run smoke tests: `robot tests/smoke/` → all pass
3. ✅ Run regression tests with mock/test environment
4. ✅ Validate HTML reports generate and contain API request/response data
5. ✅ Test data cleanup: Verify no test artifacts left in target system
6. ✅ Config loading: Test all 3 environments load correct values
7. ✅ Keyword libraries compile without syntax errors

**Manual Checks** (Phase 8+):
1. ✅ Code review: Keyword naming clarity, consistency
2. ✅ Documentation review: README and FRAMEWORK guides are complete
3. ✅ Run tests in CI/CD pipeline (Phase 9)
4. ✅ Onboarding test: New developer can follow README to run tests

---

## Decisions & Scope

**Included**:
- Bearer token authentication with refresh logic
- Multi-environment configuration (dev/staging/prod)
- Data-driven testing with CSV/JSON
- Hierarchical test organization (smoke/regression/integration)
- Generic + business-specific keyword separation
- Rich HTML reporting with API logs
- Database fixture support (fixtures.sql)

**Explicitly Excluded** (can add later):
- Performance/load testing (would need `locust` or `gatling` integration)
- API documentation auto-generation from code (Phase 8 is manual docs)
- Advanced mock/stubbing framework (would use external mock server or `responses` library)
- GraphQL API testing (framework is REST-focused; GraphQL can be added with custom keywords)
- UI automation (RF can do web UI via SeleniumLibrary, but not scope here)

---

## Further Considerations

1. **Database Integration** — Will tests need direct DB access for setup/teardown, or just through API?
   - **Recommendation**: Start with API-only (cleaner), add DB fixtures if needed for data cleanup validation

2. **Mock/Test Environment** — Do you have dedicated test environment for APIs, or will tests run against staging?
   - **Recommendation**: Use separate config file per environment; switch via `ENVIRONMENT=staging robot tests/` or similar

3. **API Documentation/OpenAPI** — Do target APIs have Swagger/OpenAPI specs?
   - **Recommendation**: Can integrate OpenAPI validators in Phase 6 for response schema validation

4. **Team Collaboration** — Will other team members contribute tests?
   - **Recommendation**: Create template files and FRAMEWORK.md style guide (Phase 8) to ensure consistency

---

## Timeline Estimate
- **Phase 1-3** (Foundation + Keywords): 6 days
- **Phase 4-6** (Tests + Config + Utilities): 7 days
- **Phase 7-8** (Initial Tests + Docs): 6 days
- **Phase 9** (CI/CD, optional): 2 days
- **Total**: ~19-21 days for full framework; ~17 days without CI/CD

Phases can be parallelized where independent (e.g., Phase 2 keyword library while Phase 1 structure is finalized).

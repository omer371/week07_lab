Week 8: UI Foundation and Basic Authentication

File: Home.py

Purpose: Main application file. Handles setting up the Streamlit page and manages session state for user login/logout.

File: user_auth_service.py

Purpose: Service placeholder. Contains mock authentication logic using hardcoded credentials to simulate a login check.

File: pages/1_Dashboard.py

Purpose: The first sample dashboard page. Demonstrates loading simple data and displaying basic content, accessible only after login.

Week 9: Security Foundation and Database Schema

File: db_setup.py

Purpose: Database handler. Manages the creation of the SQLite database file and defines the SQL schema for the users and cyber_incidents tables.

File: security_hashing.py

Purpose: Security service. Implements the core password security functions (hash_password, check_password) using the bcrypt library.

Week 10: Contextual AI Integration and Tier 3 Completion

File: ai_assistant.py

Purpose: AI Service Wrapper. Defines the AI wrapper (e.g., for Gemini API). It accepts the live data summary and formats the system instruction for contextual prompting.

File: chatbot_page.py

Purpose: Streamlit Page. The front-end interface for the AI assistant. It fetches a live summary of operational data, passes that context to the AI service, and manages the chat history.

Week 11: Project Refactoring to OOP

File: models/*.py

Purpose: OOP Entities. Defines the core data entities (user.py, security_incident.py, etc.). These classes encapsulate data and behavior for each domain.

File: services/database_manager.py

Purpose: OOP Service. Provides a unified, class-based interface to manage database connections and execute all SQL queries.

File: services/auth_manager.py

Purpose: OOP Service. Manages user login and registration by using the DatabaseManager and BcryptHasher, implementing the full OOP Authentication pattern.

File: services/ai_assistant.py

Purpose: OOP Service. The refactored version of the Week 10 AI service, demonstrating clean initialization and method calling within the new OOP structure.



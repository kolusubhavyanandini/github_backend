GitHub Cloud Connector

GitHub Cloud Connector is a Python-based tool that enables secure interaction with the GitHub API. 
It allows authentication, API calls, and exposes endpoints for fetching repositories, creating issues, and listing issues.

Features

* Authenticate using Personal Access Token (PAT)
* Fetch repositories for a user or organization
* Create issues in a repository
* List issues in a repository
* Expose REST API endpoints

Tech Stack

* Backend: Python 3.x
* Framework: FastAPI
* HTTP Requests: requests library
* Server: Uvicorn

Setup Instructions

1. Clone the repository:
   git clone [https://github.com/](https://github.com/)<your-username>/github-cloud-connector.git
   cd github-cloud-connector

2. Create a virtual environment:
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows

3. Install dependencies:
   pip install -r requirements.txt

4. Configure environment variables in a `.env` file:
   GITHUB_TOKEN=<your_personal_access_token>

5. Run the application:
   uvicorn app.main:app --reload

6. Access API docs:
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)






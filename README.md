# Cravii Backend

A basic Django project boilerplate with Django Rest Framework.

## Setup

1.  **Create Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run Migrations:**
    ```bash
    python manage.py migrate
    ```

## Running the Server

Start the development server:
```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/api/health/](http://127.0.0.1:8000/api/health/) to verify the API is running.

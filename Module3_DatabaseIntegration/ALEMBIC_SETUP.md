# Alembic Database Migration Setup Guide

This guide details how to set up Alembic migrations for your SQLAlchemy models mapping to `college_db_orm`.

---

## Step 1: Initialize Alembic

Run the following command in your terminal from the project directory where your `orm` folder lives:

```bash
# Install alembic if not already installed
pip install alembic

# Initialize alembic configuration and migrations directory
alembic init migrations
```

This will generate an `alembic.ini` file in the root folder and a `migrations/` directory structure containing version scripts and `env.py`.

---

## Step 2: Configure `alembic.ini`

Open the generated `alembic.ini` file, locate the database URL configuration line (`sqlalchemy.url`), and edit it to connect to your PostgreSQL database:

```ini
# Find the line starting with sqlalchemy.url and update it:
sqlalchemy.url = postgresql+psycopg2:///college_db_orm
```

---

## Step 3: Configure `migrations/env.py`

Open `migrations/env.py`. You need to point Alembic to your SQLAlchemy models so that it can detect schema definitions for autogeneration.

1. Add your project directory path to python path (at the top of the file).
2. Import the `Base` object from your models script.
3. Configure `target_metadata`.

Edit the file to include the following configuration:

```python
# --- Add these imports and path updates near the top ---
import sys
import os

# Ensure the 'orm' directory is in python's search path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../orm')))

# Import Base from models.py
from models import Base

# --- Locate the target_metadata variable and update it ---
# Set to models metadata for auto-migrations
target_metadata = Base.metadata
```

---

## Step 4: Run Initial Schema Migration

Run the commands below to generate the initial migration scripts based on the models in `models.py` and apply them to create the tables in `college_db_orm`:

```bash
# Autogenerate migration scripts
alembic revision --autogenerate -m "Initial schema migration"

# Apply migrations to the database (Upgrade to the latest version)
alembic upgrade head
```

---

## Step 5: Migrations for `CourseSchedule` Addition

Once you have added the new `CourseSchedule` model definition to `models.py`, use the following commands to manage the schema transition:

### 1. Generate new migration for the CourseSchedule table
```bash
alembic revision --autogenerate -m "Add CourseSchedule table"
```

### 2. Apply the upgrade
```bash
alembic upgrade head
```

### 3. Rollback / Downgrade by 1 revision (if you need to revert the change)
```bash
alembic downgrade -1
```

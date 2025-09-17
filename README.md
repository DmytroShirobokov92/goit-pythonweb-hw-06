# goit-pythonweb-hw-06

## Project Setup

### 1. Cloning

```bash
git clone <repository-url>
cd goit-pythonweb-hw-06
```

### 2. Setup

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
# or .venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### 3.Start the database

```bash
docker-compose up -d
```

### 4. Apply migrations

```bash
# Migrations are already created in the project, just apply them
alembic upgrade head
```

### 5. Run the project

```bash
python3 main.py
```

## Development

### Creating new migrations (after changes in models.py)

```bash
alembic revision --autogenerate -m "Describe your changes"
alembic upgrade head
```

### Useful commands

```bash
# Check migration status
alembic current

# Migration history
alembic history

# Connect to DB
docker exec -it goit-postgres-hw06 psql -U postgres -d postgres
```

# Justfile for AI Content Intelligence Engine

# Default recipe - show help
default:
    @just --list

# ===========================================
# DEVELOPMENT
# ===========================================

# Install Python dependencies
install-backend:
    python3 -m pip install --break-system-packages -r requirements.txt

# Install frontend dependencies
install-frontend:
    cd frontend && npm install

# Install all dependencies
install: install-backend install-frontend

# Copy environment file
setup-env:
    cp .env.example .env
    @echo "Edit .env with your ZAI_API_KEY"

# Setup complete dev environment
setup: install setup-env
    @echo "Setup complete! Run 'just dev' to start development servers."

# Start backend server (port 8000)
dev-backend:
    uvicorn app.main:app --reload --port 8000

# Start frontend dev server (port 5173)
dev-frontend:
    cd frontend && npm run dev

# Start both backend and frontend (run in separate terminals)
dev:
    @echo "Run these in separate terminals:"
    @echo "  just dev-backend   # Terminal 1"
    @echo "  just dev-frontend # Terminal 2"

# ===========================================
# DATABASE
# ===========================================

# Setup PostgreSQL database (requires PostgreSQL installed)
db-setup:
    createdb thinkerai || true
    @echo "Database 'thinkerai' ready"

# Run database migrations
db-migrate:
    python3 -c "from app.main import app; import asyncio; asyncio.run(app.router.lifespan_context(None).__aenter__())"
    @echo "Tables created - ensure DATABASE_URL is set in .env"

# ===========================================
# TESTING
# ===========================================

# Run Python tests
test-backend:
    python3 -m pytest tests/ -v

# Run frontend tests
test-frontend:
    cd frontend && npm run test

# Run all tests
test: test-backend test-frontend

# ===========================================
# LINTING & TYPE CHECKING
# ===========================================

# Lint Python code
lint-backend:
    ruff check app/

# Format Python code
format-backend:
    ruff format app/

# Lint frontend
lint-frontend:
    cd frontend && npm run lint

# ===========================================
# BUILDING
# ===========================================

# Build frontend for production
build-frontend:
    cd frontend && npm run build

# Build everything
build: build-frontend

# ===========================================
# DOCKER
# ===========================================

# Build Docker image
docker-build:
    docker build -t thinker-ai .

# Run Docker container
docker-run:
    docker run -p 8000:8000 --env-file .env thinker-ai

# ===========================================
# CLEANUP
# ===========================================

# Remove Python cache
clean-py:
    find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
    find . -type f -name "*.pyc" -delete 2>/dev/null || true

# Remove node_modules
clean-node:
    rm -rf frontend/node_modules

# Remove all build artifacts
clean: clean-py clean-node
    rm -rf frontend/dist 2>/dev/null || true

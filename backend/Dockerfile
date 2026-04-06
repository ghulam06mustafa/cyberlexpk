# Base Image
FROM python:3.11-slim

# Working Directory
WORKDIR /app

# Copy Requirements
COPY requirements.txt .

# Install Libraries
RUN pip install --timeout 300 -r requirements.txt

# Copy All Files
COPY . .

# Run App
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
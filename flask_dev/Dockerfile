# Use official Python base image
FROM python:latest

# Set the working directory inside the container
WORKDIR /app

# Copy dependency file first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install  -r requirements.txt

# Copy your application code
COPY . .

# Expose the application port
EXPOSE 5000

# Default command to run the app
CMD ["python", "index.py"]

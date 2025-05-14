# Use the official Python slim image
FROM python:3.13.3-slim

# Set working directory inside the container
WORKDIR /app

# Copy the source-code folder contents into the container
COPY source-code/ .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the app
CMD ["python", "app.py"]

# Expose the port the app runs on
EXPOSE 5000

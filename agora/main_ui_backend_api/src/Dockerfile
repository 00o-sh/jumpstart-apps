# Use a base Python image
FROM python:3.14-slim

# Create the application directory
WORKDIR /app

# Install PostgreSQL client
RUN apt-get update && apt-get install -y --no-install-recommends postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements.txt and install dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . /app

ENV MQTT_BROKER="test.mosquitto.org"
ENV MQTT_PORT="1883"
ENV MQTT_TOPIC="Store/Cameras/PeopleCount"
ENV FOOTFALL_API="http://localhost:5003/status"
ENV SI_API="http://localhost:5002/status"

# Expose the ports that the applications will use
EXPOSE 5002

# Start app
ENTRYPOINT ["/bin/bash", "init-db.sh"]
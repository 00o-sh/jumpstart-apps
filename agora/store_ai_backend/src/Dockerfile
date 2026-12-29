# Use a base Python image
FROM python:3.14-slim

# Copy application files to the container
WORKDIR /usr/src/app

# Install necessary dependencies
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

WORKDIR /tmp/opencl
RUN mkdir videos
RUN curl https://jumpstartprodsg.blob.core.windows.net/video/agora/supermarket.mp4 --output ./videos/supermarket.mp4
COPY . .

# Make port 80 available to the world outside this container
EXPOSE 8000

# Run main.py when the container launches
CMD [ "python3", "-m" , "flask", "run", "--host=0.0.0.0", "--port=8000"]
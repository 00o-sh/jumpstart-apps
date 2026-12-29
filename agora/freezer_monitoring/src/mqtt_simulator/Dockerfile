FROM python:3.14-slim

# Create app directory. Replace this with your desired work directory e.g., /app.
WORKDIR /usr/src/app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENTRYPOINT [ "python3", "main.py" ]
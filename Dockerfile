FROM python:latest
WORKDIR /app
COPY . .
CMD ["python", "PythonRWDemoFile.py"]
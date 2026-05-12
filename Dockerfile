FROM python:3.12-slim
WORKDIR /app
EXPOSE 8765
CMD ["python", "server.py"]

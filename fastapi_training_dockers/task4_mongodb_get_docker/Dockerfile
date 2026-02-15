FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "fastapi_mongodb_get_docker:app","--host", "0.0.0.0","--port","8000"]

# docker images
# docker build -t asadfaouri23/mongo .
# docker run -d -p 8000:8000 fastapi_mongodb_get_docker:v1
# http://127.0.0.1:8000/users
# to push the image we use the command "docker push asadfaouri23/mongo" 

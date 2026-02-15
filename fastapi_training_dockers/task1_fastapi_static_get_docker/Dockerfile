# For more information, please refer to https://aka.ms/vscode-docker-python
FROM python:3-slim

EXPOSE 8000

COPY requirements.txt .
RUN python -m pip install -r requirements.txt

WORKDIR /app
COPY . /app


RUN adduser -u 5678 --disabled-password --gecos "" appuser && chown -R appuser /app
USER appuser

CMD ["uvicorn", "fastapi_static_get_docker:app","--host", "0.0.0.0","--port","8000"]
# docker images
# docker build -t asadfaouri23/get_static .
# docker run -d -p 8000:8000 fastapi_static_get_docker:v1
# http://127.0.0.1:8000/info
# to push the image we use docker push asadfaouri23/get_static 

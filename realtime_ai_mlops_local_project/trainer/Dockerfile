FROM python:3.12-slim
WORKDIR /trainer
COPY trainer/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY trainer/train.py .
CMD ["python","train.py"]

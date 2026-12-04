FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY --chown=secopsuser:secopsuser app.py .
#Security best practice:Ruin as non-root user
RUN useradd -m secopsuser
USER secopsuser
EXPOSE 5000
CMD [ "python", "app.py" ]
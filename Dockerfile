FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir discord.py
COPY automod automod
CMD ["python", "-m", "automod.bot"]

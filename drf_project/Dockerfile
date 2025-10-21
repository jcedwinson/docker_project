# Base image
FROM python:3.11

# Environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt
RUN apt-get update && apt-get install -y netcat-traditional && apt-get clean

# Copy project files
COPY . .

EXPOSE 8000
#RUN python manage.py migrate
# Command
#CMD ["gunicorn", "Management_1.wsgi:application", "--bind", "0.0.0.0:8000"]
#CMD ["sh", "-c", "./wait-for-mysql.sh student_db python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
CMD ["sh", "-c", "./wait-for-mysql.sh student_db python manage.py migrate && gunicorn Management_1.wsgi:application --bind 0.0.0.0:8000 --workers 3"]
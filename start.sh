#!/bin/sh

echo "=========================================="
echo " START WEBGIS PRODUCTION"
echo "=========================================="

python manage.py migrate

echo "Menjalankan Gunicorn..."

gunicorn webumkm.wsgi:application &
GUNICORN_PID=$!

echo "Gunicorn PID: $GUNICORN_PID"

sleep 5

echo "=========================================="
echo " MULAI IMPORT DATA PRODUCTION"
echo "=========================================="

python import_production.py

echo "=========================================="
echo " CEK DATA PRODUCTION"
echo "=========================================="

python cek_data_production.py

echo "=========================================="
echo " IMPORT SELESAI"
echo "=========================================="

wait $GUNICORN_PID
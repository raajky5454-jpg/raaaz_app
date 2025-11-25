#!/bin/bash
# start.sh - quick local start
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
python create_db.py
export FLASK_APP=app.py
export FLASK_ENV=development
flask run --host=0.0.0.0 --port=5000
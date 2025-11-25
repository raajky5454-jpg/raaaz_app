#!/bin/bash
# apply_interest_cron.sh
# Call the cron endpoint to apply interest to all users.
# Make this executable: chmod +x apply_interest_cron.sh
# Set CRON_TOKEN in the script or pass as env.

CRON_TOKEN="replace_with_cron_token"
URL="http://127.0.0.1:5000/cron/apply_interest?token=${CRON_TOKEN}"
curl -X POST "$URL" -s
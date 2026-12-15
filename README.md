# Failed-Login-Detector
Python script that flags bursts of failed logins by IP
# Failed Login Detector

A Python script that reads an authentication log and flags IP addresses
with repeated failed logins in a short time window.

## How it works
1. Reads auth.log and keeps only FAILED logins
2. Groups failure times by IP address
3. Finds the most failures within any 5-minute window
4. Raises an alert if an IP reaches the limit (4 failures)
5. Saves alerts to a SQLite database (alerts.db) using SQL

## Run it
python detector.py

## Sample result
203.0.113.50 failed 6 times in 24 seconds, so it triggers an alert.
192.0.2.77 failed 5 times, but spread over about 9 hours, so it does not.

## Limitations
- Misses slow attacks spread over hours
- Misses attacks spread across many IP addresses
- Could falsely flag users behind a shared IP
- Reads logs after the fact, so it cannot block anyone

## Possible improvements
- Track failed usernames
- Flag a successful login after many failures
- Prevent duplicate alerts

## Acknowledgments
Built with Claude as a learning and debugging aid. Sample data is made up.

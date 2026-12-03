\# GymSync - Gym Slot Booking System



A console-based Python application that lets students book 1-hour campus gym slots in advance.

This is a university project.



\## Problem

Students walk into the campus gym with no booking or schedule, which causes overcrowding

and long waiting times.



\## Features

\- Book a slot for any upcoming day of the current week (06:00 to 22:00)

\- Blocks days and slots that have already passed

\- Prevents booking the same slot twice

\- Maximum 2 bookings per student per day

\- Maximum 20 students per slot, with a next-free-slot suggestion when full

\- Cancel a booking

\- View slot availability for any day

\- Bookings are saved in `gym\\\_bookings.csv` (created automatically on the first booking)



\## How to Run

1\. Install Python 3

2\. Download `gymsync.py`

3\. Run: `python gymsync.py`



\## Python Concepts Used

Functions, loops, conditionals, lists/tuples/dictionaries, file handling (csv),

exception handling, datetime module



\## Project Structure

\- `gymsync.py` - main program

\- `docs/` - project report, flowchart, presentation

\- `screenshots/` - program output screenshots


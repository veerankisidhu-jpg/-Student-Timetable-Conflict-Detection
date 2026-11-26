# -Student-Timetable-Conflict-Detection
Student Timetable Conflict Detection
Name:V.Siva Sambhavi 
 Roll number:N26V01A0389
 section:05
Overview
This Python program compares course schedules represented by strings and tuples. It detects overlapping class periods, identifies room booking clashes, checks whether rooms are unavailable during a class, and validates a proposed timetable.
Requirements
- Python 3.x
- No external libraries are required
How to run
1. Download or extract the project folder.
2. Open a terminal or command prompt in the folder.
3. Run:
python timetable_conflict.py
Data format
Each course is stored as a tuple:
(course_code, course_name, day, start_time, end_time, room)
Example:
("CS101", "Python Programming", "Monday", "09:00", "10:00", "R101")
Each unavailable room period is stored as:
(room, day, start_time, end_time)
Example:
("R101", "Monday", "09:00", "09:45")
Times use the 24-hour HH:MM format. A class ending exactly when another begins is not considered an overlap.
Main functions
Function	Purpose
time_to_minutes()	Converts a time string to minutes after midnight
periods_overlap()	Checks whether two time periods overlap
find_course_conflicts()	Finds overlapping courses on the same day
find_room_conflicts()	Finds overlapping bookings for the same room
find_unavailable_room_assignments()	Finds classes scheduled during room unavailable periods
validate_timetable()	Runs the checks and returns the results
print_report()	Displays the timetable and validation report


How to customize
Edit the courses and unavailable_rooms lists near the top of timetable_conflict.py. Add or remove tuples using the formats shown above, then run the program again.
Sample behavior
The sample data intentionally contains conflicts so you can see the program report them:
- CS101 and CS103 overlap on Monday.
- R101 is unavailable during part of CS101's period.
Concepts demonstrated
Strings, tuples, lists, nested loops, functions, conditional statements, comparisons, and basic validation.

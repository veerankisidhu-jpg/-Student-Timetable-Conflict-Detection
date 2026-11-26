"""Student Timetable Conflict Detection
A beginner-friendly Python project using strings, tuples, lists, loops and functions.

Run: python timetable_conflict.py
"""

# Course tuple format:
# (course_code, course_name, day, start_time, end_time, room)
# Time format: 24-hour HH:MM

courses = [
    ("CS101", "Python Programming", "Monday", "09:00", "10:00", "R101"),
    ("MA102", "Discrete Mathematics", "Monday", "10:00", "11:00", "R102"),
    ("CS103", "Data Structures", "Monday", "09:30", "10:30", "R103"),
    ("IT104", "Computer Networks", "Tuesday", "11:00", "12:00", "R101"),
]

# Unavailable-room tuple format:
# (room, day, start_time, end_time)
unavailable_rooms = [
    ("R101", "Monday", "09:00", "09:45"),
    ("R102", "Tuesday", "10:00", "12:00"),
]


def time_to_minutes(time_string):
    """Convert a time string such as '09:30' into minutes after midnight."""
    parts = time_string.split(":")
    if len(parts) != 2:
        raise ValueError("Time must be in HH:MM format: " + time_string)

    hour = int(parts[0])
    minute = int(parts[1])
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Invalid time: " + time_string)
    return hour * 60 + minute


def periods_overlap(start1, end1, start2, end2):
    """Return True when two periods overlap; touching endpoints are allowed."""
    return time_to_minutes(start1) < time_to_minutes(end2) and \
           time_to_minutes(start2) < time_to_minutes(end1)


def valid_period(start_time, end_time):
    """Check that the start time is earlier than the end time."""
    return time_to_minutes(start_time) < time_to_minutes(end_time)


def find_course_conflicts(schedule):
    """Find student/course clashes: two courses at the same time on one day."""
    conflicts = []
    for i in range(len(schedule)):
        for j in range(i + 1, len(schedule)):
            first = schedule[i]
            second = schedule[j]
            if first[2] == second[2] and periods_overlap(
                    first[3], first[4], second[3], second[4]):
                conflicts.append((first, second))
    return conflicts


def find_room_conflicts(schedule):
    """Find cases where the same room is assigned to overlapping classes."""
    conflicts = []
    for i in range(len(schedule)):
        for j in range(i + 1, len(schedule)):
            first = schedule[i]
            second = schedule[j]
            same_room = first[5] == second[5]
            same_day = first[2] == second[2]
            if same_room and same_day and periods_overlap(
                    first[3], first[4], second[3], second[4]):
                conflicts.append((first, second))
    return conflicts


def find_unavailable_room_assignments(schedule, unavailable):
    """Find classes scheduled in a room during its unavailable period."""
    conflicts = []
    for course in schedule:
        for blocked in unavailable:
            same_room = course[5] == blocked[0]
            same_day = course[2] == blocked[1]
            if same_room and same_day and periods_overlap(
                    course[3], course[4], blocked[2], blocked[3]):
                conflicts.append((course, blocked))
    return conflicts


def validate_timetable(schedule, unavailable):
    """Validate time values and report all timetable conflicts."""
    errors = []
    for course in schedule:
        try:
            if not valid_period(course[3], course[4]):

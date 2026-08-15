"""
Data Generator Module - Automated Academic Timetable Validation System
Generates realistic timetable data including faculty, classrooms, subjects, and schedules.
"""

import json
import random
import numpy as np
from datetime import datetime

# ============================================================
# CONFIGURATION
# ============================================================
NUM_FACULTY = 30
NUM_CLASSROOMS = 25
NUM_SUBJECTS = 40
NUM_STUDENTS = 200
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
TIME_SLOTS = ['09:00-10:00', '10:00-11:00', '11:00-12:00', 
              '12:00-13:00', '13:00-14:00', '14:00-15:00', '15:00-16:00']

BRANCHES = ['Computer Science', 'Information Technology', 'Electronics',
            'Electrical', 'Mechanical', 'Civil']
SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8]

# ============================================================
# FACULTY NAMES
# ============================================================
FACULTY_NAMES = [
    'Dr. Ramesh Kumar', 'Dr. Suresh Sharma', 'Dr. Vikram Singh', 'Dr. Anil Gupta',
    'Dr. Rajesh Verma', 'Dr. Mahesh Patel', 'Dr. Naresh Rao', 'Dr. Suresh Reddy',
    'Dr. Ramesh Iyer', 'Dr. Krishnan Nair', 'Dr. Subramanian Pillai', 'Dr. Rajan Menon',
    'Prof. Ashok Kumar', 'Prof. Vinod Sharma', 'Prof. Pradeep Gupta', 'Prof. Sandeep Singh',
    'Prof. Manish Verma', 'Prof. Deepak Patel', 'Prof. Anil Rao', 'Prof. Suresh Reddy',
    'Prof. Ramesh Iyer', 'Prof. Krishnan Nair', 'Prof. Subramanian Pillai', 'Prof. Rajan Menon',
    'Prof. Arvind Kumar', 'Prof. Rajesh Sharma', 'Prof. Dinesh Gupta', 'Prof. Pankaj Singh',
    'Prof. Sanjay Verma', 'Prof. Alok Patel'
]

# ============================================================
# CLASSROOM DEFINITIONS
# ============================================================
CLASSROOMS = [
    {'id': f'CR{i:03d}', 'name': f'Classroom {i}', 'capacity': random.choice([60, 80, 100, 120]), 'type': 'Lecture Hall'}
    for i in range(1, 16)
]
LABS = [
    {'id': f'LAB{i:03d}', 'name': f'Laboratory {i}', 'capacity': random.choice([30, 40, 50]), 'type': 'Lab'}
    for i in range(16, 26)
]
ALL_ROOMS = CLASSROOMS + LABS

# ============================================================
# SUBJECT DEFINITIONS
# ============================================================
SUBJECTS = [
    {'id': f'SUB{i:03d}', 'name': name, 'branch': branch, 'semester': sem, 
     'type': 'theory' if random.random() > 0.3 else 'lab', 'credits': random.choice([3, 4])}
    for i, (name, branch, sem) in enumerate([
        ('Data Structures', 'Computer Science', 3), ('Algorithms', 'Computer Science', 4),
        ('Operating Systems', 'Computer Science', 5), ('Database Systems', 'Computer Science', 5),
        ('Software Engineering', 'Computer Science', 6), ('Computer Networks', 'Computer Science', 5),
        ('Machine Learning', 'Computer Science', 7), ('Web Development', 'Computer Science', 6),
        ('DS Lab', 'Computer Science', 3), ('OS Lab', 'Computer Science', 5),
        ('DB Lab', 'Computer Science', 5), ('ML Lab', 'Computer Science', 7),
        ('Digital Logic', 'Information Technology', 3), ('Computer Architecture', 'Information Technology', 4),
        ('Microprocessors', 'Information Technology', 5), ('IT Workshop', 'Information Technology', 3),
        ('Cyber Security', 'Information Technology', 7), ('Cloud Computing', 'Information Technology', 6),
        ('DL Lab', 'Information Technology', 3), ('CA Lab', 'Information Technology', 4),
        ('Analog Electronics', 'Electronics', 3), ('Digital Signal Processing', 'Electronics', 4),
        ('VLSI Design', 'Electronics', 5), ('Microcontrollers', 'Electronics', 5),
        ('Embedded Systems', 'Electronics', 6), ('Communication Systems', 'Electronics', 6),
        ('AE Lab', 'Electronics', 3), ('DSP Lab', 'Electronics', 4),
        ('Circuit Analysis', 'Electrical', 3), ('Control Systems', 'Electrical', 4),
        ('Power Systems', 'Electrical', 5), ('Electrical Machines', 'Electrical', 5),
        ('CA Lab', 'Electrical', 3), ('PS Lab', 'Electrical', 5),
        ('Thermodynamics', 'Mechanical', 3), ('Fluid Mechanics', 'Mechanical', 4),
        ('Manufacturing Tech', 'Mechanical', 5), ('Heat Transfer', 'Mechanical', 5),
        ('TM Lab', 'Mechanical', 5), ('FM Lab', 'Mechanical', 4),
        ('Structural Analysis', 'Civil', 3), ('Concrete Technology', 'Civil', 4),
        ('Surveying', 'Civil', 3), ('Geotechnical Eng.', 'Civil', 5),
        ('ST Lab', 'Civil', 3), ('CT Lab', 'Civil', 4),
    ], 1)
]

# ============================================================
# FUNCTIONS
# ============================================================

def generate_faculty():
    """Generate faculty profiles."""
    faculty = []
    for i, name in enumerate(FACULTY_NAMES):
        branch = random.choice(BRANCHES)
        subjects = random.sample(SUBJECTS, min(3, len(SUBJECTS)))
        faculty.append({
            'id': f'FAC{i+1:03d}',
            'name': name,
            'branch': branch,
            'subjects': [s['id'] for s in subjects],
            'max_periods': random.randint(4, 6)
        })
    return faculty

def generate_timetable_entries(faculty, rooms, subjects):
    """Generate timetable entries with intentional conflicts for testing."""
    entries = []
    entry_id = 1
    
    # Assign faculty to subjects
    faculty_subject_map = {}
    for f in faculty:
        for sid in f['subjects']:
            faculty_subject_map[sid] = f['id']
    
    # Generate entries for each day and time slot
    for day in DAYS:
        for slot in TIME_SLOTS:
            # Generate 8-12 entries per slot (some will conflict)
            num_entries = random.randint(8, 12)
            
            for _ in range(num_entries):
                room = random.choice(rooms)
                subject = random.choice(subjects)
                faculty_id = faculty_subject_map.get(subject['id'])
                
                if not faculty_id:
                    faculty_id = random.choice(faculty)['id']
                
                # Determine student group (semester + branch combo)
                sem = random.choice(SEMESTERS)
                branch = random.choice(BRANCHES)
                section = random.choice(['A', 'B'])
                
                entries.append({
                    'id': f'E{entry_id:04d}',
                    'day': day,
                    'time_slot': slot,
                    'faculty_id': faculty_id,
                    'subject_id': subject['id'],
                    'subject_name': subject['name'],
                    'room_id': room['id'],
                    'room_name': room['name'],
                    'room_type': room['type'],
                    'semester': sem,
                    'branch': branch,
                    'section': section,
                    'subject_type': subject['type'],
                    'credits': subject['credits']
                })
                entry_id += 1
    
    return entries

def generate_student_groups():
    """Generate student group assignments."""
    groups = []
    for branch in BRANCHES:
        for sem in SEMESTERS:
            for section in ['A', 'B']:
                num_students = random.randint(25, 45)
                groups.append({
                    'branch': branch,
                    'semester': sem,
                    'section': section,
                    'num_students': num_students,
                    'group_id': f'{branch[:3]}{sem}{section}'
                })
    return groups

def get_conflict_statistics(entries):
    """Analyze conflicts in the generated timetable."""
    conflicts = {
        'faculty_overlap': [],
        'classroom_clash': [],
        'subject_conflict': [],
        'duplicate_slots': [],
        'lab_scheduling': [],
        'capacity_violation': []
    }
    
    # Faculty overlap detection
    for i, e1 in enumerate(entries):
        for e2 in entries[i+1:]:
            if (e1['day'] == e2['day'] and e1['time_slot'] == e2['time_slot'] and 
                e1['faculty_id'] == e2['faculty_id']):
                conflicts['faculty_overlap'].append({
                    'entry1': e1['id'], 'entry2': e2['id'],
                    'faculty': e1['faculty_id'], 'day': e1['day'], 'slot': e1['time_slot'],
                    'rooms': f"{e1['room_id']} & {e2['room_id']}"
                })
    
    # Classroom clash detection
    for i, e1 in enumerate(entries):
        for e2 in entries[i+1:]:
            if (e1['day'] == e2['day'] and e1['time_slot'] == e2['time_slot'] and 
                e1['room_id'] == e2['room_id'] and e1['room_type'] != 'Lab'):
                conflicts['classroom_clash'].append({
                    'entry1': e1['id'], 'entry2': e2['id'],
                    'room': e1['room_id'], 'day': e1['day'], 'slot': e1['time_slot'],
                    'subjects': f"{e1['subject_name']} & {e2['subject_name']}"
                })
    
    # Subject conflict (same subject in multiple slots for same group)
    for i, e1 in enumerate(entries):
        for e2 in entries[i+1:]:
            if (e1['day'] == e2['day'] and e1['time_slot'] == e2['time_slot'] and
                e1['subject_id'] == e2['subject_id'] and 
                e1['branch'] == e2['branch'] and e1['semester'] == e2['semester']):
                conflicts['subject_conflict'].append({
                    'entry1': e1['id'], 'entry2': e2['id'],
                    'subject': e1['subject_name'], 'day': e1['day'], 'slot': e1['time_slot']
                })
    
    # Duplicate time slots
    for i, e1 in enumerate(entries):
        for e2 in entries[i+1:]:
            if (e1['day'] == e2['day'] and e1['time_slot'] == e2['time_slot'] and
                e1['branch'] == e2['branch'] and e1['semester'] == e2['semester'] and
                e1['section'] == e2['section'] and e1['subject_id'] != e2['subject_id']):
                conflicts['duplicate_slots'].append({
                    'entry1': e1['id'], 'entry2': e2['id'],
                    'branch': e1['branch'], 'semester': e1['semester'],
                    'day': e1['day'], 'slot': e1['time_slot']
                })
    
    # Lab scheduling errors
    for i, e1 in enumerate(entries):
        for e2 in entries[i+1:]:
            if (e1['day'] == e2['day'] and e1['time_slot'] == e2['time_slot'] and
                e1['subject_type'] == 'lab' and e2['subject_type'] == 'lab' and
                e1['room_type'] != 'Lab'):
                conflicts['lab_scheduling'].append({
                    'entry1': e1['id'], 'entry2': e2['id'],
                    'subject': e1['subject_name'], 'room': e1['room_id']
                })
    
    # Capacity violation
    for entry in entries:
        room = next((r for r in ALL_ROOMS if r['id'] == entry['room_id']), None)
        if room and entry.get('num_students', 0) > room['capacity']:
            conflicts['capacity_violation'].append({
                'entry': entry['id'], 'room': entry['room_id'],
                'capacity': room['capacity'], 'students': entry.get('num_students', 0)
            })
    
    return conflicts

# ============================================================
# MAIN EXECUTION
# ============================================================
if __name__ == '__main__':
    print("Generating faculty data...")
    faculty = generate_faculty()
    
    print("Generating student groups...")
    student_groups = generate_student_groups()
    
    print("Generating timetable entries...")
    entries = generate_timetable_entries(faculty, ALL_ROOMS, SUBJECTS)
    
    print("Analyzing conflicts...")
    conflicts = get_conflict_statistics(entries)
    
    # Key metrics
    total_entries = len(entries)
    total_conflicts = sum(len(v) for v in conflicts.values())
    
    print(f"\n=== KEY METRICS ===")
    print(f"Total Faculty: {len(faculty)}")
    print(f"Total Classrooms: {len(CLASSROOMS)}")
    print(f"Total Labs: {len(LABS)}")
    print(f"Total Subjects: {len(SUBJECTS)}")
    print(f"Total Timetable Entries: {total_entries}")
    print(f"Total Conflicts Detected: {total_conflicts}")
    for k, v in conflicts.items():
        print(f"  {k}: {len(v)}")
    
    # Save data
    output_dir = '/home/ubuntu/project/timetable_validation'
    data = {
        'faculty': faculty,
        'classrooms': CLASSROOMS,
        'labs': LABS,
        'subjects': SUBJECTS,
        'entries': entries,
        'student_groups': student_groups,
        'conflicts': conflicts,
        'key_metrics': {
            'total_faculty': len(faculty),
            'total_rooms': len(ALL_ROOMS),
            'total_subjects': len(SUBJECTS),
            'total_entries': total_entries,
            'total_conflicts': total_conflicts,
            'faculty_overlap': len(conflicts['faculty_overlap']),
            'classroom_clash': len(conflicts['classroom_clash']),
            'subject_conflict': len(conflicts['subject_conflict']),
            'duplicate_slots': len(conflicts['duplicate_slots']),
            'lab_scheduling': len(conflicts['lab_scheduling']),
            'capacity_violation': len(conflicts['capacity_violation'])
        }
    }
    
    with open(f'{output_dir}/timetable_data.json', 'w') as f:
        json.dump(data, f, indent=2, default=str)
    
    print(f"\nData saved to {output_dir}/timetable_data.json")
    print("Data generation complete!")

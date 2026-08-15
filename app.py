"""
Main Application - Automated Academic Timetable Validation System
Orchestrates data generation, conflict detection, resolution, and visualization.
"""

import json
import sys
import os
from datetime import datetime

# Add project directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_generator import *
from conflict_resolver import TimetableValidator, ConflictResolver, TimetableScheduler

def main():
    print("=" * 60)
    print("AUTOMATED ACADEMIC TIMETABLE VALIDATION SYSTEM")
    print("=" * 60)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Step 1: Generate Data
    print("STEP 1: Generating Timetable Data")
    print("-" * 40)
    
    faculty = generate_faculty()
    student_groups = generate_student_groups()
    entries = generate_timetable_entries(faculty, ALL_ROOMS, SUBJECTS)
    conflicts = get_conflict_statistics(entries)
    
    total_entries = len(entries)
    total_conflicts = sum(len(v) for v in conflicts.values())
    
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
    
    print(f"  Faculty: {len(faculty)}")
    print(f"  Classrooms: {len(CLASSROOMS)}")
    print(f"  Labs: {len(LABS)}")
    print(f"  Subjects: {len(SUBJECTS)}")
    print(f"  Timetable Entries: {total_entries}")
    print(f"  Total Conflicts: {total_conflicts}")
    print()
    
    # Step 2: Validate Timetable
    print("STEP 2: Running Timetable Validation")
    print("-" * 40)
    
    validator = TimetableValidator(data)
    validation_results = validator.validate_all()
    summary = validator.get_validation_summary()
    
    for ct, result in validation_results.items():
        print(f"  {ct}: {result['count']} conflicts (Severity: {result['severity']})")
    
    print(f"\n  Validation Status: {summary['validation_status']}")
    print(f"  Conflict-Free Rate: {summary['conflict_free_rate']}%")
    print()
    
    # Step 3: Resolve Conflicts
    print("STEP 3: Resolving Scheduling Conflicts")
    print("-" * 40)
    
    resolver = ConflictResolver(data)
    resolution_report = resolver.generate_resolution_report()
    
    print(f"  Conflicts Resolved: {resolution_report['total_conflicts_resolved']}")
    print(f"  Resolution Rate: {resolution_report['resolution_rate']}%")
    print(f"  High Priority: {resolution_report['priority_summary']['high']}")
    print(f"  Medium Priority: {resolution_report['priority_summary']['medium']}")
    print(f"  Low Priority: {resolution_report['priority_summary']['low']}")
    print()
    
    # Step 4: Generate Optimized Schedule
    print("STEP 4: Generating Optimized Schedule")
    print("-" * 40)
    
    scheduler = TimetableScheduler(data)
    optimized = scheduler.generate_optimized_schedule()
    utilization = scheduler.get_resource_utilization()
    
    print(f"  Optimized Entries: {optimized['optimized_entries']}")
    print(f"  Success Rate: {optimized['success_rate']}%")
    print(f"  Avg Faculty Utilization: {utilization['avg_faculty_utilization']}%")
    print(f"  Avg Room Utilization: {utilization['avg_room_utilization']}%")
    print()
    
    # Save resolution data
    output = {
        'validation_results': validation_results,
        'validation_summary': summary,
        'resolution_report': resolution_report,
        'optimized_schedule': optimized,
        'resource_utilization': utilization
    }
    
    with open(f'{output_dir}/resolution_data.json', 'w') as f:
        json.dump(output, f, indent=2, default=str)
    
    # Step 5: Generate Visualizations
    print("STEP 5: Generating Visualizations")
    print("-" * 40)
    
    import visualization
    print("  All 14 visualizations generated!")
    print()
    
    print("=" * 60)
    print("SYSTEM GENERATION COMPLETE")
    print("=" * 60)
    print(f"Total Faculty: {len(faculty)}")
    print(f"Total Rooms: {len(ALL_ROOMS)}")
    print(f"Total Subjects: {len(SUBJECTS)}")
    print(f"Total Timetable Entries: {total_entries}")
    print(f"Total Conflicts Detected: {total_conflicts}")
    print(f"Conflicts Resolved: {resolution_report['total_conflicts_resolved']}")
    print(f"Optimized Schedule Entries: {optimized['optimized_entries']}")
    print(f"Validation Status: {summary['validation_status']}")
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == '__main__':
    main()

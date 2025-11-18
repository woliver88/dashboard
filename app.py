import dash
from dash import html, dcc
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output, State
import plotly.graph_objects as go
import plotly.express as px
from dash.exceptions import PreventUpdate

# Initialize the Dash app with Bootstrap theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True)

# Hardcoded data
overview_data = {
    'total_cases': {
        'total': 24,
        'completed': 8,
        'scheduled': 12,
        'in_progress': 4
    },
    'on_time_rate': 85,
    'avg_delay': 12,
    'occupancy': {
        'active': 6,
        'total': 8
    }
}

theatres = [
    {
        'id': 1,
        'type': 'Cardiac',
        'current_case': 'John Smith',
        'next_case': 'Sarah Johnson',
        'surgeon': 'Dr. Williams',
        'anaesthetist': 'Dr. Brown',
        'cases_completed': 3,
        'cases_total': 4,
        'staff': [
            {'name': 'Dr. Williams', 'role': 'Surgeon'},
            {'name': 'Dr. Brown', 'role': 'Anaesthetist'},
            {'name': 'Nurse Johnson', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Davis', 'role': 'Circulating Nurse'},
            {'name': 'Dr. Miller', 'role': 'Surgical Assistant'}
        ],
        'cases': [
            {'patient': 'John Smith', 'time': '08:00', 'procedure': 'CABG', 'status': 'completed'},
            {'patient': 'Sarah Johnson', 'time': '11:00', 'procedure': 'Valve Replacement', 'status': 'in progress'},
            {'patient': 'Mike Brown', 'time': '14:00', 'procedure': 'Angioplasty', 'status': 'cancelled'},
            {'patient': 'Emma Wilson', 'time': '16:00', 'procedure': 'Cardiac Catheterization', 'status': 'scheduled'}
        ],
        'current_case': {
            'patient': 'Sarah Johnson',
            'procedure': 'Valve Replacement',
            'start_time': '11:15',
            'estimated_duration': '3 hours',
            'elapsed_time': '45 minutes',
            'phase': 'Surgery in progress'
        },
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'All systems operational'
        }
    },
    {
        'id': 2,
        'type': 'Orthopedic',
        'current_case': 'Michael Chen',
        'next_case': 'Emily Davis',
        'surgeon': 'Dr. Martinez',
        'anaesthetist': 'Dr. Taylor',
        'cases_completed': 2,
        'cases_total': 5,
        'staff': [
            {'name': 'Dr. Martinez', 'role': 'Surgeon'},
            {'name': 'Dr. Taylor', 'role': 'Anaesthetist'},
            {'name': 'Nurse Anderson', 'role': 'Scrub Nurse'},
            {'name': 'Nurse White', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'Michael Chen', 'time': '08:30', 'procedure': 'Hip Replacement', 'status': 'in progress'},
            {'patient': 'Emily Davis', 'time': '11:00', 'procedure': 'Knee Arthroscopy', 'status': 'scheduled'},
            {'patient': 'Robert Lee', 'time': '12:30', 'procedure': 'Shoulder Surgery', 'status': 'scheduled'},
            {'patient': 'Lisa Park', 'time': '14:00', 'procedure': 'Fracture Repair', 'status': 'scheduled'},
            {'patient': 'Tom Harris', 'time': '15:30', 'procedure': 'Spinal Fusion', 'status': 'scheduled'}
        ],
        'current_case': {
            'patient': 'Michael Chen',
            'procedure': 'Hip Replacement',
            'start_time': '08:45',
            'estimated_duration': '2.5 hours',
            'elapsed_time': '1 hour 30 minutes',
            'phase': 'Implant placement'
        },
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'Running 15 minutes behind schedule'
        }
    },
    {
        'id': 3,
        'type': 'General',
        'current_case': 'Robert Wilson',
        'next_case': 'Lisa Anderson',
        'surgeon': 'Dr. Garcia',
        'anaesthetist': 'Dr. Lee',
        'cases_completed': 4,
        'cases_total': 4,
        'staff': [
            {'name': 'Dr. Garcia', 'role': 'Surgeon'},
            {'name': 'Dr. Lee', 'role': 'Anaesthetist'},
            {'name': 'Nurse Thompson', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Moore', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'Robert Wilson', 'time': '09:00', 'procedure': 'Appendectomy', 'status': 'completed'},
            {'patient': 'Lisa Anderson', 'time': '10:00', 'procedure': 'Cholecystectomy', 'status': 'completed'},
            {'patient': 'David Brown', 'time': '11:00', 'procedure': 'Hernia Repair', 'status': 'completed'},
            {'patient': 'Jennifer Taylor', 'time': '12:00', 'procedure': 'Laparoscopy', 'status': 'completed'}
        ],
        'current_case': None,
        'theatre_info': {
            'missing_equipment': ['Laparoscopic camera system'],
            'staff_absences': [],
            'notes': 'Equipment maintenance required'
        }
    },
    {
        'id': 4,
        'type': 'Neurosurgery',
        'current_case': 'David Thompson',
        'next_case': 'Jennifer White',
        'surgeon': 'Dr. Harris',
        'anaesthetist': 'Dr. Clark',
        'cases_completed': 1,
        'cases_total': 3,
        'staff': [
            {'name': 'Dr. Harris', 'role': 'Surgeon'},
            {'name': 'Dr. Clark', 'role': 'Anaesthetist'},
            {'name': 'Nurse Martinez', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Johnson', 'role': 'Circulating Nurse'},
            {'name': 'Dr. Wilson', 'role': 'Surgical Assistant'}
        ],
        'cases': [
            {'patient': 'David Thompson', 'time': '08:00', 'procedure': 'Brain Tumor Removal', 'status': 'completed'},
            {'patient': 'Jennifer White', 'time': '13:00', 'procedure': 'Spinal Decompression', 'status': 'scheduled'},
            {'patient': 'Mark Davis', 'time': '16:00', 'procedure': 'Aneurysm Clipping', 'status': 'scheduled'}
        ],
        'current_case': None,
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'Case completed ahead of schedule'
        }
    },
    {
        'id': 5,
        'type': 'Urology',
        'current_case': 'James Moore',
        'next_case': 'Patricia Martin',
        'surgeon': 'Dr. Lewis',
        'anaesthetist': 'Dr. Walker',
        'cases_completed': 2,
        'cases_total': 4,
        'staff': [
            {'name': 'Dr. Lewis', 'role': 'Surgeon'},
            {'name': 'Dr. Walker', 'role': 'Anaesthetist'},
            {'name': 'Nurse Green', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Adams', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'James Moore', 'time': '09:00', 'procedure': 'Prostatectomy', 'status': 'in progress'},
            {'patient': 'Patricia Martin', 'time': '11:30', 'procedure': 'Nephrectomy', 'status': 'scheduled'},
            {'patient': 'Richard Jones', 'time': '14:00', 'procedure': 'Cystoscopy', 'status': 'scheduled'},
            {'patient': 'Susan Lee', 'time': '15:00', 'procedure': 'Stone Removal', 'status': 'scheduled'}
        ],
        'current_case': {
            'patient': 'James Moore',
            'procedure': 'Prostatectomy',
            'start_time': '09:15',
            'estimated_duration': '2 hours',
            'elapsed_time': '1 hour 15 minutes',
            'phase': 'Patient preparation in progress'
        },
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'All systems operational'
        }
    },
    {
        'id': 6,
        'type': 'Plastic',
        'current_case': 'Idle',
        'next_case': 'Christopher Hall',
        'surgeon': 'Dr. Allen',
        'anaesthetist': 'Dr. Young',
        'cases_completed': 0,
        'cases_total': 2,
        'staff': [
            {'name': 'Dr. Allen', 'role': 'Surgeon'},
            {'name': 'Dr. Young', 'role': 'Anaesthetist'},
            {'name': 'Nurse Baker', 'role': 'Scrub Nurse'},
            {'name': 'Nurse King', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'Christopher Hall', 'time': '14:00', 'procedure': 'Reconstructive Surgery', 'status': 'scheduled'},
            {'patient': 'Maria Garcia', 'time': '16:00', 'procedure': 'Skin Graft', 'status': 'scheduled'}
        ],
        'current_case': None,
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': ['Dr. Allen - 10 minutes delay'],
            'notes': 'Theatre idle for 44 minutes'
        }
    },
    {
        'id': 7,
        'type': 'ENT',
        'current_case': 'Amanda King',
        'next_case': 'Daniel Wright',
        'surgeon': 'Dr. Scott',
        'anaesthetist': 'Dr. Green',
        'cases_completed': 3,
        'cases_total': 3,
        'staff': [
            {'name': 'Dr. Scott', 'role': 'Surgeon'},
            {'name': 'Dr. Green', 'role': 'Anaesthetist'},
            {'name': 'Nurse Wright', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Hill', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'Amanda King', 'time': '08:00', 'procedure': 'Tonsillectomy', 'status': 'completed'},
            {'patient': 'Daniel Wright', 'time': '09:30', 'procedure': 'Sinus Surgery', 'status': 'completed'},
            {'patient': 'Sarah Brown', 'time': '11:00', 'procedure': 'Septoplasty', 'status': 'completed'}
        ],
        'current_case': None,
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'Next case ready early'
        }
    },
    {
        'id': 8,
        'type': 'Ophthalmology',
        'current_case': 'Michelle Lopez',
        'next_case': 'Kevin Hill',
        'surgeon': 'Dr. Adams',
        'anaesthetist': 'Dr. Baker',
        'cases_completed': 1,
        'cases_total': 3,
        'staff': [
            {'name': 'Dr. Adams', 'role': 'Surgeon'},
            {'name': 'Dr. Baker', 'role': 'Anaesthetist'},
            {'name': 'Nurse Lopez', 'role': 'Scrub Nurse'},
            {'name': 'Nurse Martinez', 'role': 'Circulating Nurse'}
        ],
        'cases': [
            {'patient': 'Michelle Lopez', 'time': '10:00', 'procedure': 'Cataract Surgery', 'status': 'in progress'},
            {'patient': 'Kevin Hill', 'time': '11:00', 'procedure': 'Retinal Detachment', 'status': 'scheduled'},
            {'patient': 'Nancy Cooper', 'time': '13:00', 'procedure': 'Glaucoma Surgery', 'status': 'scheduled'}
        ],
        'current_case': {
            'patient': 'Michelle Lopez',
            'procedure': 'Cataract Surgery',
            'start_time': '10:10',
            'estimated_duration': '45 minutes',
            'elapsed_time': '20 minutes',
            'phase': 'Lens extraction'
        },
        'theatre_info': {
            'missing_equipment': [],
            'staff_absences': [],
            'notes': 'All systems operational'
        }
    }
]

alerts = [
    "Theatre 6 idle for 44 minutes",
    "Emergency slot needed for appendicectomy",
    "Theatre 2 running 15 minutes behind schedule",
    "Theatre 4 case completed ahead of schedule",
    "Equipment maintenance required in Theatre 3",
    "Anaesthetist delay in Theatre 1 - 10 minutes",
    "Theatre 7 next case ready early",
    "Theatre 5 patient preparation in progress"
]

# Monthly statistics data - multiple months
monthly_stats_data = {
    'January 2024': {
        'month': 'January 2024',
        'total_cases': 650,
        'completed': 580,
        'cancelled': 45,
        'scheduled': 25,
        'on_time_rate': 82.5,
        'avg_delay': 14.3,
        'utilization_rate': 78.2,
    'daily_stats': [
        {'date': '2024-01-01', 'cases': 24, 'completed': 22, 'on_time_rate': 85},
        {'date': '2024-01-02', 'cases': 26, 'completed': 24, 'on_time_rate': 88},
        {'date': '2024-01-03', 'cases': 28, 'completed': 26, 'on_time_rate': 82},
        {'date': '2024-01-04', 'cases': 25, 'completed': 23, 'on_time_rate': 80},
        {'date': '2024-01-05', 'cases': 27, 'completed': 25, 'on_time_rate': 85},
        {'date': '2024-01-06', 'cases': 20, 'completed': 18, 'on_time_rate': 90},
        {'date': '2024-01-07', 'cases': 18, 'completed': 16, 'on_time_rate': 88},
        {'date': '2024-01-08', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
        {'date': '2024-01-09', 'cases': 29, 'completed': 27, 'on_time_rate': 81},
        {'date': '2024-01-10', 'cases': 25, 'completed': 23, 'on_time_rate': 84},
        {'date': '2024-01-11', 'cases': 27, 'completed': 25, 'on_time_rate': 86},
        {'date': '2024-01-12', 'cases': 24, 'completed': 22, 'on_time_rate': 82},
        {'date': '2024-01-13', 'cases': 22, 'completed': 20, 'on_time_rate': 87},
        {'date': '2024-01-14', 'cases': 20, 'completed': 18, 'on_time_rate': 89},
        {'date': '2024-01-15', 'cases': 28, 'completed': 26, 'on_time_rate': 83},
        {'date': '2024-01-16', 'cases': 30, 'completed': 28, 'on_time_rate': 80},
        {'date': '2024-01-17', 'cases': 26, 'completed': 24, 'on_time_rate': 85},
        {'date': '2024-01-18', 'cases': 25, 'completed': 23, 'on_time_rate': 84},
        {'date': '2024-01-19', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
        {'date': '2024-01-20', 'cases': 23, 'completed': 21, 'on_time_rate': 86},
        {'date': '2024-01-21', 'cases': 21, 'completed': 19, 'on_time_rate': 88},
        {'date': '2024-01-22', 'cases': 29, 'completed': 27, 'on_time_rate': 81},
        {'date': '2024-01-23', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
        {'date': '2024-01-24', 'cases': 28, 'completed': 26, 'on_time_rate': 85},
        {'date': '2024-01-25', 'cases': 25, 'completed': 23, 'on_time_rate': 84},
        {'date': '2024-01-26', 'cases': 24, 'completed': 22, 'on_time_rate': 87},
        {'date': '2024-01-27', 'cases': 22, 'completed': 20, 'on_time_rate': 89},
        {'date': '2024-01-28', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
        {'date': '2024-01-29', 'cases': 26, 'completed': 24, 'on_time_rate': 85},
        {'date': '2024-01-30', 'cases': 28, 'completed': 26, 'on_time_rate': 83},
        {'date': '2024-01-31', 'cases': 25, 'completed': 23, 'on_time_rate': 86}
    ],
    'by_theatre': [
        {'theatre_id': 1, 'theatre_type': 'Cardiac', 'cases': 85, 'utilization': 82, 'on_time': 88, 'completed': 78, 'cancelled': 5},
        {'theatre_id': 2, 'theatre_type': 'Orthopedic', 'cases': 92, 'utilization': 85, 'on_time': 85, 'completed': 85, 'cancelled': 4},
        {'theatre_id': 3, 'theatre_type': 'General', 'cases': 78, 'utilization': 75, 'on_time': 90, 'completed': 75, 'cancelled': 2},
        {'theatre_id': 4, 'theatre_type': 'Neurosurgery', 'cases': 65, 'utilization': 70, 'on_time': 82, 'completed': 60, 'cancelled': 3},
        {'theatre_id': 5, 'theatre_type': 'Urology', 'cases': 88, 'utilization': 80, 'on_time': 84, 'completed': 82, 'cancelled': 4},
        {'theatre_id': 6, 'theatre_type': 'Plastic', 'cases': 72, 'utilization': 68, 'on_time': 87, 'completed': 68, 'cancelled': 2},
        {'theatre_id': 7, 'theatre_type': 'ENT', 'cases': 95, 'utilization': 88, 'on_time': 89, 'completed': 92, 'cancelled': 1},
        {'theatre_id': 8, 'theatre_type': 'Ophthalmology', 'cases': 75, 'utilization': 72, 'on_time': 91, 'completed': 73, 'cancelled': 1}
    ],
    'by_specialty': [
        {'type': 'Cardiac', 'count': 120},
        {'type': 'Orthopedic', 'count': 95},
        {'type': 'General', 'count': 88},
        {'type': 'Neurosurgery', 'count': 65},
        {'type': 'Urology', 'count': 82},
        {'type': 'Plastic', 'count': 72},
        {'type': 'ENT', 'count': 95},
        {'type': 'Ophthalmology', 'count': 75},
        {'type': 'Other', 'count': 58}
    ]
    },
    'February 2024': {
        'month': 'February 2024',
        'total_cases': 620,
        'completed': 560,
        'cancelled': 40,
        'scheduled': 20,
        'on_time_rate': 84.2,
        'avg_delay': 12.8,
        'utilization_rate': 80.1,
        'daily_stats': [
            {'date': '2024-02-01', 'cases': 22, 'completed': 20, 'on_time_rate': 87},
            {'date': '2024-02-02', 'cases': 24, 'completed': 22, 'on_time_rate': 89},
            {'date': '2024-02-03', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
            {'date': '2024-02-04', 'cases': 23, 'completed': 21, 'on_time_rate': 81},
            {'date': '2024-02-05', 'cases': 25, 'completed': 23, 'on_time_rate': 86},
            {'date': '2024-02-06', 'cases': 20, 'completed': 18, 'on_time_rate': 91},
            {'date': '2024-02-07', 'cases': 19, 'completed': 17, 'on_time_rate': 88},
            {'date': '2024-02-08', 'cases': 24, 'completed': 22, 'on_time_rate': 84},
            {'date': '2024-02-09', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
            {'date': '2024-02-10', 'cases': 23, 'completed': 21, 'on_time_rate': 85},
            {'date': '2024-02-11', 'cases': 25, 'completed': 23, 'on_time_rate': 87},
            {'date': '2024-02-12', 'cases': 22, 'completed': 20, 'on_time_rate': 83},
            {'date': '2024-02-13', 'cases': 21, 'completed': 19, 'on_time_rate': 88},
            {'date': '2024-02-14', 'cases': 19, 'completed': 17, 'on_time_rate': 90},
            {'date': '2024-02-15', 'cases': 26, 'completed': 24, 'on_time_rate': 84},
            {'date': '2024-02-16', 'cases': 28, 'completed': 26, 'on_time_rate': 81},
            {'date': '2024-02-17', 'cases': 24, 'completed': 22, 'on_time_rate': 86},
            {'date': '2024-02-18', 'cases': 23, 'completed': 21, 'on_time_rate': 85},
            {'date': '2024-02-19', 'cases': 25, 'completed': 23, 'on_time_rate': 83},
            {'date': '2024-02-20', 'cases': 22, 'completed': 20, 'on_time_rate': 87},
            {'date': '2024-02-21', 'cases': 20, 'completed': 18, 'on_time_rate': 89},
            {'date': '2024-02-22', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
            {'date': '2024-02-23', 'cases': 24, 'completed': 22, 'on_time_rate': 84},
            {'date': '2024-02-24', 'cases': 26, 'completed': 24, 'on_time_rate': 86},
            {'date': '2024-02-25', 'cases': 23, 'completed': 21, 'on_time_rate': 85},
            {'date': '2024-02-26', 'cases': 22, 'completed': 20, 'on_time_rate': 88},
            {'date': '2024-02-27', 'cases': 21, 'completed': 19, 'on_time_rate': 90},
            {'date': '2024-02-28', 'cases': 25, 'completed': 23, 'on_time_rate': 83},
            {'date': '2024-02-29', 'cases': 24, 'completed': 22, 'on_time_rate': 86}
        ],
        'by_theatre': [
            {'theatre_id': 1, 'theatre_type': 'Cardiac', 'cases': 82, 'utilization': 85, 'on_time': 90, 'completed': 76, 'cancelled': 4},
            {'theatre_id': 2, 'theatre_type': 'Orthopedic', 'cases': 88, 'utilization': 87, 'on_time': 87, 'completed': 82, 'cancelled': 3},
            {'theatre_id': 3, 'theatre_type': 'General', 'cases': 75, 'utilization': 78, 'on_time': 92, 'completed': 72, 'cancelled': 2},
            {'theatre_id': 4, 'theatre_type': 'Neurosurgery', 'cases': 62, 'utilization': 72, 'on_time': 85, 'completed': 58, 'cancelled': 2},
            {'theatre_id': 5, 'theatre_type': 'Urology', 'cases': 85, 'utilization': 83, 'on_time': 86, 'completed': 80, 'cancelled': 3},
            {'theatre_id': 6, 'theatre_type': 'Plastic', 'cases': 70, 'utilization': 71, 'on_time': 89, 'completed': 66, 'cancelled': 2},
            {'theatre_id': 7, 'theatre_type': 'ENT', 'cases': 92, 'utilization': 90, 'on_time': 91, 'completed': 89, 'cancelled': 1},
            {'theatre_id': 8, 'theatre_type': 'Ophthalmology', 'cases': 73, 'utilization': 75, 'on_time': 93, 'completed': 71, 'cancelled': 1}
        ],
        'by_specialty': [
            {'type': 'Cardiac', 'count': 115},
            {'type': 'Orthopedic', 'count': 90},
            {'type': 'General', 'count': 85},
            {'type': 'Neurosurgery', 'count': 62},
            {'type': 'Urology', 'count': 80},
            {'type': 'Plastic', 'count': 70},
            {'type': 'ENT', 'count': 92},
            {'type': 'Ophthalmology', 'count': 73},
            {'type': 'Other', 'count': 53}
        ]
    },
    'March 2024': {
        'month': 'March 2024',
        'total_cases': 680,
        'completed': 610,
        'cancelled': 50,
        'scheduled': 20,
        'on_time_rate': 81.8,
        'avg_delay': 15.2,
        'utilization_rate': 79.5,
        'daily_stats': [
            {'date': '2024-03-01', 'cases': 25, 'completed': 23, 'on_time_rate': 84},
            {'date': '2024-03-02', 'cases': 27, 'completed': 25, 'on_time_rate': 86},
            {'date': '2024-03-03', 'cases': 29, 'completed': 27, 'on_time_rate': 81},
            {'date': '2024-03-04', 'cases': 26, 'completed': 24, 'on_time_rate': 79},
            {'date': '2024-03-05', 'cases': 28, 'completed': 26, 'on_time_rate': 84},
            {'date': '2024-03-06', 'cases': 22, 'completed': 20, 'on_time_rate': 89},
            {'date': '2024-03-07', 'cases': 20, 'completed': 18, 'on_time_rate': 87},
            {'date': '2024-03-08', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
            {'date': '2024-03-09', 'cases': 30, 'completed': 28, 'on_time_rate': 80},
            {'date': '2024-03-10', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
            {'date': '2024-03-11', 'cases': 28, 'completed': 26, 'on_time_rate': 85},
            {'date': '2024-03-12', 'cases': 25, 'completed': 23, 'on_time_rate': 81},
            {'date': '2024-03-13', 'cases': 23, 'completed': 21, 'on_time_rate': 86},
            {'date': '2024-03-14', 'cases': 21, 'completed': 19, 'on_time_rate': 88},
            {'date': '2024-03-15', 'cases': 29, 'completed': 27, 'on_time_rate': 82},
            {'date': '2024-03-16', 'cases': 31, 'completed': 29, 'on_time_rate': 79},
            {'date': '2024-03-17', 'cases': 27, 'completed': 25, 'on_time_rate': 84},
            {'date': '2024-03-18', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
            {'date': '2024-03-19', 'cases': 28, 'completed': 26, 'on_time_rate': 81},
            {'date': '2024-03-20', 'cases': 24, 'completed': 22, 'on_time_rate': 85},
            {'date': '2024-03-21', 'cases': 22, 'completed': 20, 'on_time_rate': 87},
            {'date': '2024-03-22', 'cases': 30, 'completed': 28, 'on_time_rate': 80},
            {'date': '2024-03-23', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
            {'date': '2024-03-24', 'cases': 29, 'completed': 27, 'on_time_rate': 84},
            {'date': '2024-03-25', 'cases': 26, 'completed': 24, 'on_time_rate': 83},
            {'date': '2024-03-26', 'cases': 25, 'completed': 23, 'on_time_rate': 86},
            {'date': '2024-03-27', 'cases': 23, 'completed': 21, 'on_time_rate': 89},
            {'date': '2024-03-28', 'cases': 28, 'completed': 26, 'on_time_rate': 81},
            {'date': '2024-03-29', 'cases': 27, 'completed': 25, 'on_time_rate': 84},
            {'date': '2024-03-30', 'cases': 29, 'completed': 27, 'on_time_rate': 82},
            {'date': '2024-03-31', 'cases': 26, 'completed': 24, 'on_time_rate': 85}
        ],
        'by_theatre': [
            {'theatre_id': 1, 'theatre_type': 'Cardiac', 'cases': 90, 'utilization': 83, 'on_time': 86, 'completed': 82, 'cancelled': 6},
            {'theatre_id': 2, 'theatre_type': 'Orthopedic', 'cases': 95, 'utilization': 86, 'on_time': 83, 'completed': 88, 'cancelled': 5},
            {'theatre_id': 3, 'theatre_type': 'General', 'cases': 80, 'utilization': 76, 'on_time': 88, 'completed': 77, 'cancelled': 2},
            {'theatre_id': 4, 'theatre_type': 'Neurosurgery', 'cases': 68, 'utilization': 71, 'on_time': 80, 'completed': 63, 'cancelled': 3},
            {'theatre_id': 5, 'theatre_type': 'Urology', 'cases': 92, 'utilization': 81, 'on_time': 82, 'completed': 86, 'cancelled': 4},
            {'theatre_id': 6, 'theatre_type': 'Plastic', 'cases': 75, 'utilization': 69, 'on_time': 85, 'completed': 71, 'cancelled': 2},
            {'theatre_id': 7, 'theatre_type': 'ENT', 'cases': 98, 'utilization': 89, 'on_time': 87, 'completed': 95, 'cancelled': 1},
            {'theatre_id': 8, 'theatre_type': 'Ophthalmology', 'cases': 78, 'utilization': 73, 'on_time': 89, 'completed': 76, 'cancelled': 1}
        ],
        'by_specialty': [
            {'type': 'Cardiac', 'count': 125},
            {'type': 'Orthopedic', 'count': 98},
            {'type': 'General', 'count': 90},
            {'type': 'Neurosurgery', 'count': 68},
            {'type': 'Urology', 'count': 88},
            {'type': 'Plastic', 'count': 75},
            {'type': 'ENT', 'count': 98},
            {'type': 'Ophthalmology', 'count': 78},
            {'type': 'Other', 'count': 60}
        ]
    },
    'April 2024': {
        'month': 'April 2024',
        'total_cases': 640,
        'completed': 575,
        'cancelled': 48,
        'scheduled': 17,
        'on_time_rate': 83.5,
        'avg_delay': 13.5,
        'utilization_rate': 77.8,
        'daily_stats': [
            {'date': '2024-04-01', 'cases': 23, 'completed': 21, 'on_time_rate': 86},
            {'date': '2024-04-02', 'cases': 25, 'completed': 23, 'on_time_rate': 88},
            {'date': '2024-04-03', 'cases': 27, 'completed': 25, 'on_time_rate': 82},
            {'date': '2024-04-04', 'cases': 24, 'completed': 22, 'on_time_rate': 81},
            {'date': '2024-04-05', 'cases': 26, 'completed': 24, 'on_time_rate': 85},
            {'date': '2024-04-06', 'cases': 21, 'completed': 19, 'on_time_rate': 90},
            {'date': '2024-04-07', 'cases': 19, 'completed': 17, 'on_time_rate': 88},
            {'date': '2024-04-08', 'cases': 25, 'completed': 23, 'on_time_rate': 84},
            {'date': '2024-04-09', 'cases': 28, 'completed': 26, 'on_time_rate': 81},
            {'date': '2024-04-10', 'cases': 24, 'completed': 22, 'on_time_rate': 84},
            {'date': '2024-04-11', 'cases': 26, 'completed': 24, 'on_time_rate': 86},
            {'date': '2024-04-12', 'cases': 23, 'completed': 21, 'on_time_rate': 83},
            {'date': '2024-04-13', 'cases': 22, 'completed': 20, 'on_time_rate': 87},
            {'date': '2024-04-14', 'cases': 20, 'completed': 18, 'on_time_rate': 89},
            {'date': '2024-04-15', 'cases': 27, 'completed': 25, 'on_time_rate': 83},
            {'date': '2024-04-16', 'cases': 29, 'completed': 27, 'on_time_rate': 80},
            {'date': '2024-04-17', 'cases': 25, 'completed': 23, 'on_time_rate': 85},
            {'date': '2024-04-18', 'cases': 24, 'completed': 22, 'on_time_rate': 84},
            {'date': '2024-04-19', 'cases': 26, 'completed': 24, 'on_time_rate': 82},
            {'date': '2024-04-20', 'cases': 23, 'completed': 21, 'on_time_rate': 86},
            {'date': '2024-04-21', 'cases': 21, 'completed': 19, 'on_time_rate': 88},
            {'date': '2024-04-22', 'cases': 28, 'completed': 26, 'on_time_rate': 81},
            {'date': '2024-04-23', 'cases': 25, 'completed': 23, 'on_time_rate': 83},
            {'date': '2024-04-24', 'cases': 27, 'completed': 25, 'on_time_rate': 85},
            {'date': '2024-04-25', 'cases': 24, 'completed': 22, 'on_time_rate': 84},
            {'date': '2024-04-26', 'cases': 23, 'completed': 21, 'on_time_rate': 87},
            {'date': '2024-04-27', 'cases': 22, 'completed': 20, 'on_time_rate': 89},
            {'date': '2024-04-28', 'cases': 26, 'completed': 24, 'on_time_rate': 82},
            {'date': '2024-04-29', 'cases': 25, 'completed': 23, 'on_time_rate': 85},
            {'date': '2024-04-30', 'cases': 27, 'completed': 25, 'on_time_rate': 83}
        ],
        'by_theatre': [
            {'theatre_id': 1, 'theatre_type': 'Cardiac', 'cases': 83, 'utilization': 81, 'on_time': 87, 'completed': 77, 'cancelled': 4},
            {'theatre_id': 2, 'theatre_type': 'Orthopedic', 'cases': 89, 'utilization': 84, 'on_time': 84, 'completed': 84, 'cancelled': 3},
            {'theatre_id': 3, 'theatre_type': 'General', 'cases': 76, 'utilization': 74, 'on_time': 89, 'completed': 73, 'cancelled': 2},
            {'theatre_id': 4, 'theatre_type': 'Neurosurgery', 'cases': 63, 'utilization': 69, 'on_time': 83, 'completed': 59, 'cancelled': 2},
            {'theatre_id': 5, 'theatre_type': 'Urology', 'cases': 86, 'utilization': 79, 'on_time': 85, 'completed': 81, 'cancelled': 3},
            {'theatre_id': 6, 'theatre_type': 'Plastic', 'cases': 71, 'utilization': 67, 'on_time': 86, 'completed': 67, 'cancelled': 2},
            {'theatre_id': 7, 'theatre_type': 'ENT', 'cases': 93, 'utilization': 87, 'on_time': 88, 'completed': 90, 'cancelled': 1},
            {'theatre_id': 8, 'theatre_type': 'Ophthalmology', 'cases': 74, 'utilization': 71, 'on_time': 90, 'completed': 72, 'cancelled': 1}
        ],
        'by_specialty': [
            {'type': 'Cardiac', 'count': 118},
            {'type': 'Orthopedic', 'count': 93},
            {'type': 'General', 'count': 86},
            {'type': 'Neurosurgery', 'count': 63},
            {'type': 'Urology', 'count': 84},
            {'type': 'Plastic', 'count': 71},
            {'type': 'ENT', 'count': 93},
            {'type': 'Ophthalmology', 'count': 74},
            {'type': 'Other', 'count': 58}
        ]
    }
}

# Create overview stats cards
def create_overview_cards():
    cases = overview_data['total_cases']
    return dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Total Cases", className="card-title"),
                    html.H2(f"{cases['total']}", className="mb-2"),
                    html.P([
                        html.Span(f"Completed: {cases['completed']}", className="badge bg-success me-2"),
                        html.Span(f"Scheduled: {cases['scheduled']}", className="badge bg-info me-2"),
                        html.Span(f"In Progress: {cases['in_progress']}", className="badge bg-warning")
                    ], className="mb-0")
                ])
            ], className="h-100")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("On Time Start Rate", className="card-title"),
                    html.H2(f"{overview_data['on_time_rate']}%", className="mb-0")
                ])
            ], className="h-100")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Average Delay Start", className="card-title"),
                    html.H2(f"{overview_data['avg_delay']} min", className="mb-0")
                ])
            ], className="h-100")
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Occupancy Status", className="card-title"),
                    html.H2(f"{overview_data['occupancy']['active']}/{overview_data['occupancy']['total']} Theatres", className="mb-0")
                ])
            ], className="h-100")
        ], width=3)
    ], className="mb-4")

# Create theatre cards
def create_theatre_cards():
    cards = []
    for theatre in theatres:
        progress_percent = (theatre['cases_completed'] / theatre['cases_total']) * 100 if theatre['cases_total'] > 0 else 0
        remaining_percent = 100 - progress_percent
        
        card = dcc.Link(
            dbc.Card([
            dbc.CardHeader(f"Theatre {theatre['id']}", className="fw-bold"),
            dbc.CardBody([
                html.P([
                    html.Strong("Type: "),
                    theatre['type']
                ], className="mb-2"),
                html.P([
                    html.Strong("Current: "),
                        theatre['current_case']['patient'] if isinstance(theatre.get('current_case'), dict) else (theatre.get('current_case') or 'Idle')
                ], className="mb-2"),
                html.P([
                    html.Strong("Next: "),
                    theatre['next_case']
                ], className="mb-2"),
                html.P([
                    html.Strong("Surgeon: "),
                    theatre['surgeon']
                ], className="mb-1"),
                html.P([
                    html.Strong("Anaesthetist: "),
                    theatre['anaesthetist']
                ], className="mb-3"),
                html.Div([
                    html.Div(
                        style={
                            'width': f'{progress_percent}%',
                            'height': '20px',
                            'backgroundColor': '#28a745',
                            'display': 'inline-block'
                        }
                    ),
                    html.Div(
                        style={
                            'width': f'{remaining_percent}%',
                            'height': '20px',
                            'backgroundColor': '#dc3545',
                            'display': 'inline-block'
                        }
                    )
                ], style={'width': '100%', 'border': '1px solid #dee2e6', 'borderRadius': '4px', 'overflow': 'hidden'}),
                html.Small(
                    f"{theatre['cases_completed']}/{theatre['cases_total']} cases",
                    className="text-muted mt-1 d-block"
                )
            ])
            ], className="h-100 clickable-card"),
            href=f"/theatre/{theatre['id']}",
            style={'textDecoration': 'none', 'color': 'inherit'}
        )
        cards.append(dbc.Col(card, width=3, className="mb-3"))
    
    return dbc.Row(cards, className="mb-4")

# Create theatre detail view
def create_theatre_detail_view(theatre_id):
    # Find the theatre
    theatre = next((t for t in theatres if t['id'] == theatre_id), None)
    if not theatre:
        return html.Div("Theatre not found", className="text-center")
    
    # Check if there's a detailed current case (dict) or just a string
    # The detailed current_case is stored separately, check if it exists and is a dict
    detailed_current_case = None
    if 'current_case' in theatre and isinstance(theatre.get('current_case'), dict):
        detailed_current_case = theatre['current_case']
    # Also check the old format where current_case might be a string like 'Idle'
    has_active_case = detailed_current_case is not None and theatre.get('current_case') != 'Idle'
    
    status_color = "success" if has_active_case else "secondary"
    status_text = "Active" if has_active_case else "Idle"
    
    # Helper function to get status badge
    def get_status_badge(status):
        color_map = {
            'completed': 'success',
            'in progress': 'warning',
            'scheduled': 'info',
            'cancelled': 'danger'
        }
        return dbc.Badge(status.title(), color=color_map.get(status, 'secondary'), className="me-2")
    
    return dbc.Container([
        # Header with back button
        dbc.Row([
            dbc.Col([
                dcc.Link(
                    dbc.Button("← Back to Dashboard", color="secondary", outline=True, className="mb-3"),
                    href="/",
                    style={'textDecoration': 'none'}
                ),
                html.H1(f"Theatre {theatre['id']} - {theatre['type']}", className="mb-3"),
                dbc.Badge(status_text, color=status_color, className="mb-4", style={'fontSize': '18px', 'padding': '8px 16px'})
            ])
        ], className="mb-4"),
        
        # Main content in 2 columns
        dbc.Row([
            # Left column - Staff and Current Case
            dbc.Col([
                # Staff Roster
                dbc.Card([
                    dbc.CardHeader("Staff Roster", className="fw-bold"),
                    dbc.CardBody([
                        html.Ul([
                            html.Li(f"{member['name']} - {member['role']}", className="mb-2")
                            for member in theatre['staff']
                        ], style={'listStyle': 'none', 'padding': 0})
                    ])
                ], className="mb-4"),
                
                # Current Case Information
                *([dbc.Card([
                    dbc.CardHeader("Current Case", className="fw-bold"),
                    dbc.CardBody([
                        html.P([
                            html.Strong("Patient: "),
                            detailed_current_case['patient']
                        ], className="mb-2"),
                        html.P([
                            html.Strong("Procedure: "),
                            detailed_current_case['procedure']
                        ], className="mb-2"),
                        html.P([
                            html.Strong("Start Time: "),
                            detailed_current_case['start_time']
                        ], className="mb-2"),
                        html.P([
                            html.Strong("Elapsed Time: "),
                            detailed_current_case['elapsed_time']
                        ], className="mb-2"),
                        html.P([
                            html.Strong("Estimated Duration: "),
                            detailed_current_case['estimated_duration']
                        ], className="mb-2"),
                        html.P([
                            html.Strong("Current Phase: "),
                            detailed_current_case['phase']
                        ], className="mb-0")
                    ])
                ], className="mb-4")] if detailed_current_case else [dbc.Alert("No case currently in progress", color="info", className="mb-4")])
            ], width=6),
            
            # Right column - Cases List and Theatre Info
            dbc.Col([
                # Today's Cases
                dbc.Card([
                    dbc.CardHeader("Today's Cases", className="fw-bold"),
                    dbc.CardBody([
                        html.Div([
                            dbc.Row([
                                dbc.Col([
                                    html.P([
                                        html.Strong(f"{case['time']} - "),
                                        case['patient']
                                    ], className="mb-1"),
                                    html.P(case['procedure'], className="text-muted mb-2")
                                ], width=8),
                                dbc.Col([
                                    get_status_badge(case['status'])
                                ], width=4, className="text-end")
                            ], className="mb-3 border-bottom pb-2")
                            for case in sorted(theatre['cases'], key=lambda x: x['time'])
                        ])
                    ])
                ], className="mb-4"),
                
                # Theatre Information
                dbc.Card([
                    dbc.CardHeader("Theatre Information", className="fw-bold"),
                    dbc.CardBody([
                        html.Div([
                            *([html.H6("Missing Equipment:", className="mb-2"),
                               html.Ul([
                                   html.Li(item, className="mb-1 text-danger")
                                   for item in theatre['theatre_info']['missing_equipment']
                               ], style={'listStyle': 'none', 'padding': 0})] if theatre['theatre_info']['missing_equipment'] else []),
                            
                            *([html.H6("Staff Absences:", className="mb-2 mt-3"),
                               html.Ul([
                                   html.Li(item, className="mb-1 text-warning")
                                   for item in theatre['theatre_info']['staff_absences']
                               ], style={'listStyle': 'none', 'padding': 0})] if theatre['theatre_info']['staff_absences'] else []),
                            
                            html.H6("Notes:", className="mb-2 mt-3"),
                            html.P(theatre['theatre_info']['notes'], className="mb-0")
                        ])
                    ])
                ])
            ], width=6)
        ]),
        
        # Scrolling Alerts
        create_scrolling_alerts()
    ], fluid=True, style={
        'maxWidth': '100%',
        'padding': '20px',
        'minHeight': '100vh',
        'backgroundColor': '#f8f9fa',
        'width': '100%',
        'paddingBottom': '90px'  # Increased to accommodate larger scrolling bar
    })

# Create scrolling alerts
def create_scrolling_alerts():
    # Create a long string of alerts separated by spaces for continuous scrolling
    alerts_text = " • ".join(alerts) + " • "  # Add separator
    # Duplicate for seamless infinite scroll
    scrolling_content = alerts_text * 2
    
    return html.Div([
        html.Div(
            scrolling_content,
            id="scrolling-text",
            style={
                'whiteSpace': 'nowrap',
                'animation': 'scroll 40s linear infinite',
                'fontSize': '27px',  # Increased from 18px (50% bigger)
                'padding': '18px 0',  # Increased from 12px (50% bigger)
                'color': '#dc3545',
                'fontWeight': 'bold',
                'display': 'inline-block'
            }
        )
    ], style={
        'width': '100%',
        'overflow': 'hidden',
        'backgroundColor': '#fff3cd',
        'borderTop': '3px solid #ffc107',  # Increased from 2px (50% bigger)
        'position': 'fixed',
        'bottom': 0,
        'left': 0,
        'right': 0,
        'zIndex': 1000,
        'boxShadow': '0 -3px 7.5px rgba(0,0,0,0.1)'  # Increased shadow (50% bigger)
    })

# Create monthly statistics view
def create_monthly_view(selected_month='January 2024'):
    stats = monthly_stats_data.get(selected_month, monthly_stats_data['January 2024'])
    available_months = list(monthly_stats_data.keys())
    
    # Prepare data for charts
    dates = [d['date'] for d in stats['daily_stats']]
    daily_cases = [d['cases'] for d in stats['daily_stats']]
    daily_on_time = [d['on_time_rate'] for d in stats['daily_stats']]
    
    theatre_ids = [f"Theatre {t['theatre_id']}" for t in stats['by_theatre']]
    theatre_cases = [t['cases'] for t in stats['by_theatre']]
    theatre_utilization = [t['utilization'] for t in stats['by_theatre']]
    
    specialty_types = [s['type'] for s in stats['by_specialty']]
    specialty_counts = [s['count'] for s in stats['by_specialty']]
    
    # Create charts
    # Cases Over Time
    fig_cases_over_time = go.Figure()
    fig_cases_over_time.add_trace(go.Scatter(
        x=dates,
        y=daily_cases,
        mode='lines+markers',
        name='Daily Cases',
        line=dict(color='#007bff', width=2),
        marker=dict(size=6)
    ))
    fig_cases_over_time.update_layout(
        title='Cases Over Time',
        xaxis_title='Date',
        yaxis_title='Number of Cases',
        hovermode='x unified',
        template='plotly_white',
        height=300
    )
    
    # Cases by Theatre
    fig_cases_by_theatre = go.Figure()
    fig_cases_by_theatre.add_trace(go.Bar(
        x=theatre_ids,
        y=theatre_cases,
        name='Cases',
        marker_color='#28a745'
    ))
    fig_cases_by_theatre.update_layout(
        title='Cases by Theatre',
        xaxis_title='Theatre',
        yaxis_title='Number of Cases',
        template='plotly_white',
        height=300
    )
    
    # Cases by Specialty
    fig_cases_by_specialty = go.Figure()
    fig_cases_by_specialty.add_trace(go.Pie(
        labels=specialty_types,
        values=specialty_counts,
        hole=0.4
    ))
    fig_cases_by_specialty.update_layout(
        title='Cases by Specialty',
        template='plotly_white',
        height=300
    )
    
    # Status Distribution
    status_data = {
        'Completed': stats['completed'],
        'Cancelled': stats['cancelled'],
        'Scheduled': stats['scheduled']
    }
    fig_status = go.Figure()
    fig_status.add_trace(go.Pie(
        labels=list(status_data.keys()),
        values=list(status_data.values()),
        hole=0.4,
        marker_colors=['#28a745', '#dc3545', '#17a2b8']
    ))
    fig_status.update_layout(
        title='Status Distribution',
        template='plotly_white',
        height=300
    )
    
    # On-Time Performance
    fig_on_time = go.Figure()
    fig_on_time.add_trace(go.Scatter(
        x=dates,
        y=daily_on_time,
        mode='lines+markers',
        name='On-Time Rate (%)',
        line=dict(color='#ffc107', width=2),
        marker=dict(size=6),
        fill='tonexty',
        fillcolor='rgba(255, 193, 7, 0.2)'
    ))
    fig_on_time.add_hline(
        y=stats['on_time_rate'],
        line_dash="dash",
        line_color="red",
        annotation_text=f"Monthly Average: {stats['on_time_rate']}%"
    )
    fig_on_time.update_layout(
        title='On-Time Performance',
        xaxis_title='Date',
        yaxis_title='On-Time Rate (%)',
        hovermode='x unified',
        template='plotly_white',
        height=300
    )
    
    # Theatre Utilization
    fig_utilization = go.Figure()
    fig_utilization.add_trace(go.Bar(
        x=theatre_ids,
        y=theatre_utilization,
        name='Utilization (%)',
        marker_color='#6f42c1'
    ))
    fig_utilization.update_layout(
        title='Theatre Utilization',
        xaxis_title='Theatre',
        yaxis_title='Utilization (%)',
        template='plotly_white',
        height=300
    )
    
    return dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                dcc.Link(
                    dbc.Button("← Back to Dashboard", color="secondary", outline=True, className="mb-3"),
                    href="/",
                    style={'textDecoration': 'none'}
                ),
                html.H1(f"Monthly Statistics", className="mb-2"),
                dbc.Row([
                    dbc.Col([
                        html.Label("Select Month:", className="me-2 fw-bold"),
                        dcc.Dropdown(
                            id='month-selector',
                            options=[{'label': month, 'value': month} for month in available_months],
                            value=selected_month,
                            clearable=False,
                            style={'width': '100%'}
                        )
                    ], width=4, className="mb-3")
                ]),
                html.P(f"Date Range: {stats['month']}", className="text-muted mb-4")
            ])
        ], className="mb-4"),
        
        # Section 1: KPI Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Total Cases", className="card-title"),
                        html.H2(f"{stats['total_cases']}", className="mb-0")
                    ])
                ], className="h-100")
            ], width=2),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Completed", className="card-title"),
                        html.H2(f"{stats['completed']}", className="mb-0 text-success")
                    ])
                ], className="h-100")
            ], width=2),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Cancelled", className="card-title"),
                        html.H2(f"{stats['cancelled']}", className="mb-0 text-danger")
                    ])
                ], className="h-100")
            ], width=2),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("On-Time Rate", className="card-title"),
                        html.H2(f"{stats['on_time_rate']}%", className="mb-0")
                    ])
                ], className="h-100")
            ], width=2),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Avg Delay", className="card-title"),
                        html.H2(f"{stats['avg_delay']} min", className="mb-0")
                    ])
                ], className="h-100")
            ], width=2),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("Utilization", className="card-title"),
                        html.H2(f"{stats['utilization_rate']}%", className="mb-0")
                    ])
                ], className="h-100")
            ], width=2)
        ], className="mb-4"),
        
        # Section 2: Charts Row 1
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_cases_over_time)
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_cases_by_theatre)
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        
        # Section 3: Charts Row 2
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_cases_by_specialty)
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_status)
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        
        # Section 4: Charts Row 3
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_on_time)
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        dcc.Graph(figure=fig_utilization)
                    ])
                ])
            ], width=6)
        ], className="mb-4"),
        
        # Section 5: Theatre Performance Table
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Theatre Performance Summary", className="fw-bold"),
                    dbc.CardBody([
                        dbc.Table([
                            html.Thead([
                                html.Tr([
                                    html.Th("Theatre"),
                                    html.Th("Type"),
                                    html.Th("Cases"),
                                    html.Th("Completed"),
                                    html.Th("Cancelled"),
                                    html.Th("Utilization %"),
                                    html.Th("On-Time %")
                                ])
                            ]),
                            html.Tbody([
                                html.Tr([
                                    html.Td(f"Theatre {t['theatre_id']}"),
                                    html.Td(t['theatre_type']),
                                    html.Td(t['cases']),
                                    html.Td(t['completed']),
                                    html.Td(t['cancelled']),
                                    html.Td(t['utilization']),
                                    html.Td(t['on_time'])
                                ]) for t in stats['by_theatre']
                            ])
                        ], bordered=True, hover=True, responsive=True, striped=True)
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        
        # Scrolling Alerts
        create_scrolling_alerts()
    ], fluid=True, style={
        'maxWidth': '100%',
        'padding': '20px',
        'minHeight': '100vh',
        'backgroundColor': '#f8f9fa',
        'width': '100%',
        'paddingBottom': '90px'  # Increased to accommodate larger scrolling bar
    })

# Create main dashboard layout
def create_main_dashboard():
    return dbc.Container([
        html.Div([
            # Header with navigation
            dbc.Row([
                dbc.Col([
                    html.H1("Operating Theatre Dashboard", className="text-center mb-2")
                ], width=12),
                dbc.Col([
                    html.Div([
                        dcc.Link(
                            dbc.Button("Monthly View", color="primary", className="mt-2"),
                            href="/monthly",
                            style={'textDecoration': 'none'}
                        )
                    ], className="text-center")
                ], width=12)
            ], className="mb-4"),
        
        # Section 1: Overview Stats
        create_overview_cards(),
        
        # Section 2: Theatre Cards
        create_theatre_cards(),
        
        # Section 3: Scrolling Alerts (will be fixed at bottom)
        create_scrolling_alerts()
    ], style={'paddingBottom': '90px'})  # Add padding to prevent content from being hidden behind fixed alerts (increased for larger scrolling bar)
    
], fluid=True, style={
    'maxWidth': '100%',
    'padding': '20px',
    'minHeight': '100vh',
        'backgroundColor': '#f8f9fa',
        'width': '100%'
    })

# Define app layout with routing
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    dcc.Store(id='selected-month-store', data='January 2024'),
    html.Div(id='page-content')
])

# Add CSS for scrolling animation
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            @keyframes scroll {
                0% {
                    transform: translateX(0);
                }
                100% {
                    transform: translateX(-50%);
                }
            }
            body {
                overflow-x: hidden;
            }
            .card {
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                transition: transform 0.2s;
            }
            .card:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 8px rgba(0,0,0,0.15);
            }
            .clickable-card {
                cursor: pointer;
            }
            .clickable-card:hover {
                transform: translateY(-3px);
                box-shadow: 0 6px 12px rgba(0,0,0,0.2);
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

# Routing callback
@app.callback(
    Output('page-content', 'children'),
    Input('url', 'pathname'),
    Input('selected-month-store', 'data'),
    prevent_initial_call=False
)
def display_page(pathname, selected_month):
    if pathname is None or pathname == '/':
        return create_main_dashboard()
    elif pathname == '/monthly':
        return create_monthly_view(selected_month or 'January 2024')
    elif pathname.startswith('/theatre/'):
        try:
            theatre_id = int(pathname.split('/')[-1])
            return create_theatre_detail_view(theatre_id)
        except (ValueError, IndexError):
            return html.Div("Invalid theatre ID", className="text-center p-5")
    else:
        return html.Div("404 - Page not found", className="text-center p-5")

# Callback to update selected month store when month selector changes
@app.callback(
    Output('selected-month-store', 'data'),
    Input('month-selector', 'value'),
    prevent_initial_call=True
)
def update_selected_month(selected_month):
    return selected_month or 'January 2024'

if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.0.0', port=8050)


from pyscript import document
from pyodide.ffi import create_proxy

# Club data dictionary
club_info = {
    "Science Club": {
        'name': 'Science Club',
        'moderator': 'Ms. Jameelyn Maramag',
        'meeting_dates': 'Tuesdays (3:00 PM - 4:00 PM), Fridays (2:00 PM - 3:00 PM)',
        'location': 'Room 404',
        'members': '18',
        'category': 'Academic'
    },
    "Math Club": {
        'name': 'Math Club',
        'moderator': 'Ms. Yannis Fernandez',
        'meeting_dates': 'Wednesdays and Fridays (3:00 PM - 4:00 PM)',
        'location': 'Room 406',
        'members': '23',
        'category': 'Academic'
    },
    "Communication Arts Club": {
        'name': 'Communication Arts Club',
        'moderator': 'Mr. Nichol Gabuya',
        'meeting_dates': 'Monday (2:30 PM - 4:30 PM)',
        'location': 'Room 404',
        'members': '16',
        'category': 'Academic'
    },
    "Social Science Club": {
        'name': 'Social Science Club',
        'moderator': 'Mr. Roberto Lim',
        'meeting_dates': 'Tuesdays and Thursdays (3:00 PM - 4:00 PM)',
        'location': 'Room 409',
        'members': '21',
        'category': 'Academic'
    },
    "Glee Club": {
        'name': 'Glee Club',
        'moderator': 'Mr. Denver Martin',
        'meeting_dates': 'Mondays and Fridays (3:00 PM - 4:30 PM)',
        'location': 'HS Music Room',
        'members': '28',
        'category': 'Extra-Curricular'
    },
    "Dance Club": {
        'name': 'Dance Club',
        'moderator': 'Mr. Alfred Cases',
        'meeting_dates': 'Tuesdays (3:00 PM - 4:30 PM)',
        'location': 'Theatro Presciosa',
        'members': '27',
        'category': 'Extra-Curricular'
    },
    "Marching Band": {
        'name': 'Marching Band',
        'moderator': 'Mr. Emilio Alumno',
        'meeting_dates': 'Mondays, Tuesdays, and Wednesdays (3:00 PM - 4:30 PM)',
        'location': 'Marching Band Room',
        'members': '42',
        'category': 'Extra-Curricular'
    },
    "Cadet Officer Candidate Corps": {
        'name': 'Cadet Officer Candidate Corps',
        'moderator': 'SSgt. Jemima David',
        'meeting_dates': 'Wednesdays (2:30 PM - 4:30 PM)',
        'location': 'Quadrangle / Theatro Presciosa / 4th Floor Hallway',
        'members': '15',
        'category': 'Extra-Curricular'
    },
    "Basketball Varsity": {
        'name': 'Basketball Varsity',
        'moderator': 'Mr. Adrian Ruiz',
        'meeting_dates': 'Mondays (3:00 PM - 5:00 PM)',
        'location': 'Quadrangle',
        'members': '16',
        'category': 'Extra-Curricular'
    },
    "Volleyball Varsity": {
        'name': 'Volleyball Varsity',
        'moderator': 'Mr. Adrian Ruiz',
        'meeting_dates': 'Wednesdays (3:00 PM - 4:00 PM)',
        'location': 'Quadrangle',
        'members': '23',
        'category': 'Extra-Curricular'
    }
}


def show_info(evt=None):
    """Read current selection and write a formatted HTML summary into `#output`."""
    sel = document.getElementById('clubSelect')
    if not sel:
        return
    val = sel.value
    if not val:
        document.getElementById('output').innerHTML = '<p>Please select a club.</p>'
        return
    info = club_info.get(val)
    if not info:
        document.getElementById('output').innerHTML = '<p>No information available for that club.</p>'
        return
    html = f"""
    <div class='card p-3'>
      <h3>{info['name']}</h3>
      <p><strong>Moderator:</strong> {info.get('moderator','')}</p>
      <p><strong>Meeting Dates:</strong> {info.get('meeting_dates','')}</p>
      <p><strong>Location:</strong> {info.get('location','')}</p>
      <p><strong>Members:</strong> {info.get('members','')}</p>
      <p><strong>Category:</strong> {info.get('category','')}</p>
    </div>
    """
    document.getElementById('output').innerHTML = html


def setup():
    sel = document.getElementById('clubSelect')
    if sel:
        # Attach change listener so info updates when selection changes
        sel.addEventListener('change', create_proxy(show_info))


setup()
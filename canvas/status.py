#!/usr/bin/env python3
"""Print the state of the Canvas course. Read-only.

    python3 canvas/status.py
"""
from canvas import COURSE, call, paged

c = call(f'/courses/{COURSE}', params={'include[]': ['syllabus_body', 'total_students', 'term']})
print(c['name'])
print(f"  code            {c.get('course_code')}")
print(f"  term            {(c.get('term') or {}).get('name')}")
print(f"  state           {c.get('workflow_state')}")
print(f"  students        {c.get('total_students')}")
print(f"  course public   {bool(c.get('is_public'))}")
print(f"  syllabus public {bool(c.get('public_syllabus'))}")
print(f"  home page       {c.get('default_view')}")
print(f"  syllabus body   {len(c.get('syllabus_body') or '')} characters")

staff = paged(f'/courses/{COURSE}/enrollments', {'type[]': ['TeacherEnrollment', 'TaEnrollment']})
print('  staff           ' + ', '.join(f"{e['user']['name']} ({e['type'][:-10]})" for e in staff))

for label, path, key in [
        ('pages', f'/courses/{COURSE}/pages', 'title'),
        ('modules', f'/courses/{COURSE}/modules', 'name'),
        ('assignments', f'/courses/{COURSE}/assignments', 'name'),
        ('announcements', f'/courses/{COURSE}/discussion_topics', 'title')]:
    params = {'only_announcements': 'true'} if label == 'announcements' else None
    items = paged(path, params)
    print(f'  {label:<15} {len(items)}')
    for x in items[:20]:
        print(f'      {x.get(key)}')

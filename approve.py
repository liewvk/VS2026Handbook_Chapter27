from pathlib import Path
 
def write_report(text, approved=False):
    if not approved:
        return 'No file written: approval required'
    Path('report.txt').write_text(text, encoding='utf-8')
    return 'Report written'
 
print(write_report('Quarterly draft'))
print(write_report('Approved quarterly draft', approved=True))


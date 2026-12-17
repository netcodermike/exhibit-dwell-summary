from collections import defaultdict
from math import isfinite
from statistics import median

def analyze(data):
    groups=defaultdict(list)
    visits=data['visits']
    if not isinstance(visits, list):
        raise ValueError('Expected a list of visits')
    for name,seconds in visits:
        if not isinstance(name,str) or not name.strip() or type(seconds) not in (int,float) or not isfinite(seconds) or seconds<0:
            raise ValueError('Invalid dwell observation')
        groups[name].append(seconds)
    rows=[]
    for name,values in sorted(groups.items()):
        values.sort()
        count=len(values)
        index=(9*count+9)//10-1
        rows.append({'name':name,'count':count,'median':median(values),'p90':values[index]})
    return {'secondsByExhibit': {name: sum(groups[name]) for name in sorted(groups)},
            'visits':len(visits),'exhibits':rows}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)

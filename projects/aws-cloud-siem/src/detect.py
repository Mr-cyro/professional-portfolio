"""Offline detection demonstration for synthetic CloudTrail records."""
import json
import sys
from collections import defaultdict, deque
from datetime import datetime, timedelta


def detect(events):
    findings, failures, seen = [], defaultdict(deque), set()
    for e in sorted(events, key=lambda x: x['eventTime']):
        eid = e['eventID']
        if eid in seen:
            continue
        seen.add(eid)
        t = datetime.fromisoformat(e['eventTime'].replace('Z', '+00:00'))
        actor = (e.get('userIdentity') or {}).get('arn', 'unknown')
        ip = e.get('sourceIPAddress', 'unknown')
        name = e['eventName']
        def add(rule, severity, evidence):
            findings.append(dict(rule=rule, severity=severity, time=e['eventTime'], actor=actor, source_ip=ip, evidence=evidence))
        if name == 'ConsoleLogin' and (e.get('responseElements') or {}).get('ConsoleLogin') == 'Failure' and actor != 'unknown' and ip != 'unknown':
            q = failures[(actor, ip)]
            while q and t - q[0][0] > timedelta(minutes=5):
                q.popleft()
            q.append((t, eid))
            if len(q) == 3:
                add('Repeated console login failures', 'MEDIUM', [x[1] for x in q])
        if name in ('StopLogging', 'DeleteTrail') and not e.get('errorCode'):
            add('CloudTrail logging changed', 'HIGH', [eid])
        if name == 'ConsoleLogin' and (e.get('responseElements') or {}).get('ConsoleLogin') == 'Success' and (e.get('userIdentity') or {}).get('type') == 'Root' and (e.get('additionalEventData') or {}).get('MFAUsed') == 'No':
            add('Root console login without MFA', 'CRITICAL', [eid])
    return findings

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        events = json.load(f)['Records']
    print(json.dumps(detect(events), indent=2))

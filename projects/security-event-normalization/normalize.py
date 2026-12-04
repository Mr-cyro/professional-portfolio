"""Local reference normalizer for synthetic CloudTrail management events."""
from datetime import datetime, timezone
import json
import sys


def normalize(event):
    if not isinstance(event, dict):
        raise ValueError('not_object')
    for field in ('eventID', 'eventTime', 'eventSource', 'eventName'):
        if not isinstance(event.get(field), str) or not event[field].strip():
            raise ValueError('missing_or_invalid_' + field)
    try:
        timestamp = datetime.fromisoformat(event['eventTime'].replace('Z', '+00:00'))
        if timestamp.tzinfo is None:
            raise ValueError()
        timestamp = timestamp.astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')
    except (ValueError, OverflowError):
        raise ValueError('invalid_timestamp') from None
    response = event.get('responseElements')
    # Only ConsoleLogin has an explicit success mapping in this example.
    outcome = 'unknown'
    if event.get('errorCode') or event.get('errorMessage'):
        outcome = 'failure'
    elif event['eventName'] == 'ConsoleLogin' and isinstance(response, dict):
        value = response.get('ConsoleLogin')
        outcome = 'success' if value == 'Success' else 'failure' if value == 'Failure' else 'unknown'
    return {'schema_version': '1', 'event_id': event['eventID'],
            'timestamp': timestamp, 'service': event['eventSource'],
            'action': event['eventName'], 'outcome': outcome}


def process(events):
    accepted, rejected, seen, duplicates = [], [], {}, 0
    for index, event in enumerate(events):
        try:
            row = normalize(event)
            key = row['event_id']
            canonical = json.dumps(event, sort_keys=True, separators=(',', ':'))
            if key in seen:
                if seen[key] != canonical:
                    raise ValueError('event_id_conflict')
                duplicates += 1
                continue
            seen[key] = canonical
            accepted.append(row)
        except ValueError as exc:
            rejected.append({'record_index': index, 'reason': str(exc)})
    return {'accepted': accepted, 'quarantine': rejected, 'duplicates': duplicates}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as source:
        events = json.load(source)
    if not isinstance(events, list):
        sys.exit('Expected a JSON array of synthetic records.')
    print(json.dumps(process(events), indent=2))

from datetime import datetime

def add(moment):
    moment_in_seconds = moment.timestamp()
    gigasecond = 1_000_000_000
    return datetime.fromtimestamp(moment_in_seconds + gigasecond)

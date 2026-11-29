
#The objective is to convert each raw log entry into a dictionary like this:
#2026-10-25T17:30:00 [INFO] Server started
#2026-10-25T17:30:02 [INFO] Database connected
#2026-10-25T17:30:04 [WARN] Memory usage reached 85%
#{
#    "timestamp": "2026-10-25T17:30:08",
#    "level": "ERROR",
#    "message": "Memory allocation failed"
#}

def parse_logs(filepath: str) -> list[dict]:
    events = []

    with open(filepath, "r") as file:
        for line in file:
            words = line.strip().split(maxsplit=2) # limits how many times we split a string
            events.append({
                "timestamp": words[0],
                "level": words[1].strip("[]"),
                "message": words[2]
            })

    return events
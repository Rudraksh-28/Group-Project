import csv, datetime, os

csv_path = ""

csv_fields = ["id","title","priority","due","completed","created_at"]

"""id is int /title is a string /priority is an int (12345 ect)/ due is a str, None is completred or a bool/ created at is str
"""
def now_iso():
    """ I need to return current time as a simple iso string 
    """
    return datetime.datetime.now().isoformat(timespec= "seconds")

def next_id(tasks):
    """
    given a list of task dicts retun the next available integar id if there are no tasks return 1
    """
    if not tasks:
        return 1
    # finding the maximum id amongst the tasks
    max_id = 0
    for t in tasks:
        if t["id"] > max_id:
            max_id = t["id"]
    return max_id + 1

def load_tasks(path = csv_path):
    """ read tasks from csv to list[dict]
 if the file is missing or empty return[]

 for each row we convert the types 
    """
    if not os.path.exists(path):
        return []
    
    tasks = []
    with open(path, newline= "", encoding= "utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != csv_fields:
            raise ValueError(f"bad csv header expexed{csv_fields} got {reader.fieldnames}")

        for row in reader:
            if not row.get("id"):
                continue
            task = {
                "id": int(row["id"]),
                "title": row["title"],
                "priority": int(row["priority"]),
                "due": row["due"] if row["due"] else None,
                "completed": row["completed"].lower() == "true",
                "created_at": row["created_at"],
            }
            tasks.append(tasks)
        return tasks

def save_tasks(tasks, path= csv_path):
    """ save list[dict] to csv file at path
    """
    os.makedirs(os.path.dirname(path), exist_ok= True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames= csv_fields)
        writer.writeheader()
        for task in tasks:
            writer.writerow(task)({
                "id": task["id"],
                "title": task["title"],
                "priority": task["priority"],
                "due": task["due"] if task["due"] else "",
                "completed": str(task["completed"]),
                "created_at": task["created_at"], 
            })


            
def list_tasks(tasks, sort_by = "priotity", only = "all"):
    if only == "completed":
        filtered = [t for t in tasks if t["completed"]]
    elif only == "pending":
        filtered = [t for t in tasks if not t["completed"]]
    else:
        filtered = list(tasks) 
    
    if sort_by =="due":
        key_fn = lambda t: (t["due"] is None, t["due"])
    elif sort_by == "id":
        key_fn = lambda t: t["id"]
    else: # default to priority
        key_fn = lambda t: t["priority"]
    rows = sorted(filtered, key = key_fn)
    print("ID | Title | Priority | Due Date | Completed | Created At")
    for t in rows:
        done = "Yes" if t["completed"] else "No"
        due = t["due"] or "-"
        print(f"{t['id']} | {t['title']} | {t['priority']} | {due} | {done} | {t['created_at']}")



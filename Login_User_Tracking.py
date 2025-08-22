
#this code needs to be ordered by date via .sort() or sorted(x) commands
#this code needs to include date, user names, machine names, types and login/logout status
def get_event_date(event):
    return event.date
    
def current_users(events):
    events.sort(key = get_event_date) #this will sort events by date
    machines = {} #every machine will be a key with user names as values
    for event in events:
        if event.machine not in machines:
            machines[event.machine]=set() #set the value of the key to event.machine
        if event.type == "login": #event to say if the event is a login or logout
            machines[event.machine].add(event.user) #adds user name if they logged in
        elif event.type == "logout":
            machines [event.machine].discard(event.user) #removes user name if they logged out
    return machines

def generate_report(machines):
    for machine, users in machines.items(): #takes machines and users as tuples
        if len(users) > 0:
            user_list = ", ".join(users) #if there are more than 0 user, joins user names as a string Ex: Mary, Sue, Adam
            print(f"{machine}: {user_list}")

class Event:

    def __init__(self, event_date, event_type, machine_name, user): 
     
        
        self.date = event_date
        self.type = event_type
        self.machine = machine_name
        self.user = user
        

events = [
  #look above to class Event: to understand the formatting
    Event('2020-01-21 12:45:56', 'login', 'myworkstation.local', 'jordan'),
    Event('2020-01-22 15:53:42', 'logout', 'webserver.local', 'jordan'),
    Event('2020-01-21 18:53:21', 'login', 'webserver.local', 'lane'),
    Event('2020-01-22 10:25:34', 'logout', 'myworkstation.local', 'jordan'),
    Event('2020-01-21 08:20:01', 'login', 'webserver.local', 'jordan'),
    Event('2020-01-23 11:24:35', 'logout', 'mailserver.local', 'chris'),
]

users = current_users(events)
print(users)

generate_report(users)

#Final Print         
#{'webserver.local': {'lane'}, 'myworkstation.local': set(), 'mailserver.local': {'chris'}}
#webserver.local: lane
#mailserver.local: chris
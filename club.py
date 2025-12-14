from pyscript import document, display


#Each club is stored as a dictionary with detailed information
#Keys: "Name of the club", "Description", "Meeting time".
#Keys make it easy to access specific club information
March = {
    "Name of the club": "Marching Band",
    "Description": "Instrumental ensemble focusing on marching performances.",
    "Meeting time": "Mondays-Wednesdays 3:00 PM - 4:30PM",
    "Location": "6th Floor Music Room",
    "Club Moderator": "Mr. Emilio Alumno",
    "Number of members": 43,
    "Category": "Performing Arts"
}

Glee = {
    "Name of the club": "Glee Club",
    "Description": "Choir for singers of all levels.",
    "Meeting time": "Mondays & Fridays 3:00 PM - 4:30 PM",
    "Location": "The Highschool Music Room",
    "Club Moderator": "Mr. Denver Martin",
    "Number of members": 25,
    "Category": "Performing Arts"
}

Cocc = {
    "Name of the club": "COCC",
    "Description": "A club to instill discipline and create future leaders",
    "Meeting time": "Wednesdays 2:30 PM - 4:30PM",
    "Location": "Quadrangle/Teatro Preciosa",
    "Club Moderator": "SSgt Jemima David, PA (Res)",
    "Number of members": 18,
    "Category": "Leadership"
}

Dance = {
    "Name of the club": "Dance Club",
    "Description": "Contemporary and cultural dance practice and performances.",
    "Meeting time": "Tuesdays 3:00 PM - 5:00 PM",
    "Location": "Teatro Preciosa",
    "Club Moderator": "Mr. Alfred Cases",
    "Number of members": 22,
    "Category": "Performing Arts"
}

Social = {
    "Name of the club": "Social Sciences Club",
    "Description": "Discussions, talks and projects on social science topics.",
    "Meeting time": "Tuesday & Thursday 3:00 PM - 4:00 PM",
    "Location": "Room 409",
    "Club Moderator": "Mr. Roberto Lim",
    "Number of members": 16,
    "Category": "Social Sciences"
}

Math = {
    "Name of the club": "Math Guild",
    "Description": "Club for math enthusiasts to explore advanced topics and competitions.",
    "Meeting time": "Monday 2:30 PM - 4:30 PM",
    "Location": "Room 404",
    "Club Moderator": "Mr. Gabriel Gabuya",
    "Number of members": 20,
    "Category": "Academic"
}


#dictionary that contains all club dictionaries allows easy access to any club by name
clubs = {
    "March": March,
    "Glee": Glee,
    "Cocc": Cocc,
    "Dance": Dance,
    "Social": Social,
    "Math": Math
}

# These lines connect Python to HTML elements on the page
select = document.getElementById("Clubs")
output = document.getElementById("output")

#Takes a club dictionary and converts it to a formatted string
#Takes dictionary "c" and accesses each key using c['key_name']
#Creates a formatted string with f-string (f"...{variable}...")
#returns a multi-line string with all the club information nicely formatted
def format_club(c):
    return (
        f"Name of the club: {c['Name of the club']}\n"
        f"Description: {c['Description']}\n"
        f"Meeting time: {c['Meeting time']}\n"
        f"Location: {c['Location']}\n"
        f"Club Moderator: {c['Club Moderator']}\n"
        f"Number of members: {c['Number of members']}"
    )

#the main function that runs when the user clicks a button
#retrieves the selected club and displays its information
def information(evt=None):
    """Called by the button (py-click='information')."""
    # Get the selected club name from the dropdown menu
    val = select.value if select is not None else None
    
    # Look up the club in the clubs dictionary using the selected value
    club = clubs.get(val)
    
    # Check if a club was found
    if club:
        # Format the club information and display it
        output.innerText = format_club(club)
    else:
        # If no club selected or club not found, show error message
        output.innerText = "No club selected."
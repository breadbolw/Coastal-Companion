# Coastal-Companion
An interactive Python application that recommends Oahu beaches based on user preferences, swimming ability, and planned activities.

Program summary:
Our program, "Coastal Companion" asks questions about location, 
activity, and swim ability which in return outputs the beach that matches the users
answers. The location depends on the users decision on which side of the island 
they want to go to. The activity is what the user plans on doing, surf, casual swim,
or a gathering for friends or family. The swim ability is a slider that ranges from
0 - 100. Each output is carefully considered. The output page contains back buttons, 
which return to the start screen, and favorite buttons which allows the user to store
the beaches name in the favorites screen. Which is a screen that provides a list, and
a clear button that clears the list. And a back button that also returns to the start.
Each photo is labeled beach1-36 to easily manage the dictionary. 

NOTE: The amount of times you click the favorites button is the amount of times
it appears on the favorites list / screen.

Run Instructions:
Tkinter is already installed so you just need to use the import command.
- pip3 isn't so you need to open a terminal and type: python3 -m venv myenv (ENTER)
- activate the environment by typing: source myenv/bin/activate (ENTER)
- install PILLOW library: pip3 install pillow
- lastly to verify type: pip list
^ If it still doesnt work install pip
- type into the terminal: curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py (ENTER)
- then type: python3 get-pip.py
- Successfully installed means it worked
You will need 37 photos in the file. The first photo will be the start picture. 
The other 36 is the output beaches. Beach1-9 is in the North section. Beach10-18
is West, Beach19-27 is South, and lastly Beach28-36 is East. But there is fallback
code in case there is no output photos so the only photo you really need is beach.jpg


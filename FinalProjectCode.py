import tkinter as tk
from PIL import Image, ImageTk

def show_frame(frame):
    frame.tkraise()

# Store user selections
user_answers = {
    "location": None,
    "activity": None,
    "swim": None
}

#list and function
favorites = []
def reset_favorites():
    favorites.clear()
    favorites_listbox.delete(0, tk.END)

#screen itself; dimensions color name
root = tk.Tk()
root.title("Beach Finder")
root.geometry("360x640") 
root.configure(bg="#12F5EA")


# Diff screens
start_screen = tk.Frame(root, bg="#EAD393")
location_screen = tk.Frame(root, bg="#D0F0FF")
activity_screen = tk.Frame(root, bg="#D0F0FF")
swim_screen = tk.Frame(root, bg="#D0F0FF")
favorites_screen = tk.Frame(root, bg="#FFFACD")
favorites_screen.place(relwidth=1, relheight=1)

#favorites screen
favorites_label = tk.Label(
    favorites_screen,
    text="Your Favorite Beaches:",
    font=("Arial", 20, "bold"),
    bg="#FFFACD"
)
favorites_label.pack(pady=20)

favorites_listbox = tk.Listbox(favorites_screen, font=("Arial", 16), width=30, height=15)
favorites_listbox.pack(pady=10)

#clear button
tk.Button(
    favorites_screen,
    text="Clear Favorites",
    font=("Arial", 16),
    fg="red",
    command=reset_favorites
).pack(pady=10)

#back button on favs screen
tk.Button(
    favorites_screen,
    text="Back",
    font=("Arial", 16),
    command=lambda: show_frame(start_screen)
).pack(pady=20)

for f in (start_screen, location_screen, activity_screen, swim_screen):
    f.place(relwidth=1, relheight=1)

#list
locations = ["North", "West", "South", "East"]
activities = ["Surfing", "Casual Swim", "Gathering"]
swim_levels = ["Good", "Moderate", "Bad"]

#dict with key
beach_database = {
    #north
    ("North", "Surfing", "Good"):      {"name": "Ehukai Beach Park",              "image": "beach1.jpg",  "desc": "One of the best breaks in the world located on the North Shore of Oahu. This break features a big beach with glassy waves that break over very shallow reefs. This very dangerous beach is sought after by more experienced surfers during winter."},
    ("North", "Surfing", "Moderate"):  {"name": "Sunset Beach",          "image": "beach2.jpg",  "desc": "Hidden beach that sits along the North Shore, strong current and powerfull heavy waves during the winter season. Perfect for experienced surfers. Summer time is perfect for amateur surfers with some whitewash."},
    ("North", "Surfing", "Bad"):       {"name": "Polo Beach",              "image": "beach3.jpg",  "desc": "Just down the road from mokuleia hidden into the neighborhood. This beach has some rocks on its edges creating some sort of barrier. However past that is perfect for longboarding or stand up paddling. Shallow waters meters out from shore."},

    ("North", "Casual Swim", "Good"):      {"name": "Ke Iki Beach",     "image": "beach4.jpg", "desc": "One of the most heavies and dangerous shorebreaks. During winter swells closeouts are a common pattern. This beach is for very experienced swimmers, even during the summer. It may look calm hoever, the waves are unpredictable, very hard to get out."},
    ("North", "Casual Swim", "Moderate"):  {"name": "Shark's Cove",         "image": "beach5.jpg", "desc": "Closed off from open ocean sharks cove makes a great snorkelling spot. Must watch out during the winter, especially for those swimming on the outside of the tide pools. The waves outside the rock formations can spill over resulting in strong currents."},
    ("North", "Casual Swim", "Bad"):       {"name": "Kuilima Cove",   "image": "beach6.jpg", "desc": "A protected cove along the north shore, Kuilima Beach is an excellent spot for swimmers who want to snorkel. This beach hosts marine life within its gentle reefs and also turtles. The rock formation on the outside reefs keeps large waves from crashing into the bay."},

    ("North", "Gathering", "Good"):      {"name": "Waimea Bay",             "image": "beach7.jpg",  "desc": "One of the best attractions for surfing, Waimea bay has it all in terms of water activities. Its huge beach is good for family gatherings, surfing and even rock jumping. Beware as the parking lot is small compared to what the beach can hold. Requires adequate swimming ability."},
    ("North", "Gathering", "Moderate"):  {"name": "Haleiwa Beach Park", "image": "beach8.jpg",  "desc": "The waters are calm however the terrain is a bit rocky. The park contains restrooms and showers, perfect for laying down mats."},
    ("North", "Gathering", "Bad"):       {"name": "Mokuleia",           "image": "beach9.jpg",  "desc": "Located on the northwest point of Oahu. This beach offers sandy shorebreaks and a reef break on the outside protecting swimmers from big waves. Great for fishing and watching surfers while being in the shade with family on the soft sand."},

    # West
    ("West", "Surfing", "Good"):      {"name": "Makaha",             "image": "beach10.jpg", "desc": "Makaha Beach is a popular surfing sport along the west shore. The beach features a heavy shorebreak mainly due to the backwash from the sloping shoreline. Beginners are not advised to surf here due to the wave size in the winter."},
    ("West", "Surfing", "Moderate"):  {"name": "Keawaula (Yoks)",    "image": "beach11.jpg", "desc": "This beach is also known as Yoks, a popular spot for locals. This beach offers powerful hollow breaks over a shallow reef. Depending where you are it can be sandy as well. Consistent for intermediate to advanced surfers."},
    ("West", "Surfing", "Bad"):       {"name": "Makua",              "image": "beach12.jpg", "desc": "Most beaches on the west side for surfing contain huge waves. During the summer when its calm body boarding is more popular. Surf at your own risk, deep drop, no lifeguard, and most west side beaches are home to strong currents."},

    ("West", "Casual Swim", "Good"):      {"name": "Kaena Point",     "image": "beach13.jpg", "desc": "To get to this point you can either hike or illegaly drive there from the north side. It features tide pools perfect for shelling. However during the winter fins are required and winter swells bring big waves and strong currents."},
    ("West", "Casual Swim", "Moderate"):  {"name": "Electric Beach",  "image": "beach14.jpg", "desc": "Electric beach is a popular spot for snorkeling and diving. It is known mostly for its warm waters produced by the nearby powerplant which attract sharks. Visitors should be careful of the strong currents and the blast from the pipes which are not beginner friendly."},
    ("West", "Casual Swim", "Bad"):       {"name": "Pokai Bay",       "image": "beach15.jpg", "desc": "Pokai bay is a protected bay in the heart of Waianae. This spot is very family friendly and features calm waters which are best for beginner level surfers and swimmers."},

    ("West", "Gathering", "Good"):      {"name": "Nanakuli Beach Park","image": "beach16.jpg","desc": "This beach park offers many grassy areas and sandy areas for gatherings. Perfect for playing sports in the sand or on the court. Contains bathrooms and showers."},
    ("West", "Gathering", "Moderate"):  {"name": "Keaau",              "image": "beach17.jpg","desc": "Keaau is a scenic beach park and a campground located in Waianae. It's a good place to watch the sunset with friends and family. Despite some of its rocky areas	 It's a generally safe sandy entry beach with calm waters."},
    ("West", "Gathering", "Bad"):       {"name": "Ko Olina",           "image": "beach18.jpg","desc": "Ko’olina consists of four man-made beaches on the west coast of Oahu. These hotelfront beaches are perfect for swimming and snorkeling. The beaches are open to the public from 8am to sunset"},

    # South
    ("South", "Surfing", "Good"):      {"name": "Kewalos",           "image": "beach19.jpg","desc": "This surf spot is located near Alamoana. During strong swells typically in the summer the waves can get huge. Especially during the tour boat incident. This surf spot is for experienced surfers and swimmers."},
    ("South", "Surfing", "Moderate"):  {"name": "White Plains",      "image": "beach20.jpg","desc": "White plains is a great spot for emerging surfers. However the surroundings sometimes contain sulfer due to the military base. The water is fairly dirty, and the current can be quite strong."},
    ("South", "Surfing", "Bad"):       {"name": "Kuhio Beach",       "image": "beach21.jpg","desc": "Kuhio beach is perfect for beginner surfers. Especially for children at baby queens, adults at canoes, and experienced surfers at Queens. The waves are consistent for long boarders. However some dangers include other beginner surfers running you over, learn to turtle roll."},

    ("South", "Casual Swim", "Good"):      {"name": "China Walls",     "image": "beach22.jpg","desc": "China walls has a nice jump off with deep waters. However this spot is for more experienced swimmers, since waves can be unexpected and sweep you off or into the rocks. When jumping in or getting out you must be able to time it."},
    ("South", "Casual Swim", "Moderate"):  {"name": "Cromwells",       "image": "beach23.jpg","desc": "Cromwells is a good hangout spot located near Diamond Head. This beach has a sandy beach with calm waters and a surf break further out. There's also a rockwall with a cove that used to be home to a private yacht."},
    ("South", "Casual Swim", "Bad"):       {"name": "Haunama Bay",     "image": "beach24.jpg","desc": "Haunama bay is a nature reserve. Visitors are allowed to swim but are encouraged to not step on the coral, as it has dealt with damage even with educational videos in the lobby area."},

    ("South", "Gathering", "Good"):      {"name": "Halona",             "image":"beach25.jpg","desc":"Also known as cockroack cove, this cove is located on the bottom of the parking spot near the blowhole. The waves can get rough, but the sand and scenery is perfect for friends and family."},
    ("South", "Gathering", "Moderate"):  {"name": "Nimitz",                "image":"beach26.jpg","desc":"Nimitz contains pavillions and picnic tables, perfect for family gatherings and potlucks. The swimming conditions however can be a bit rocky but some kids enjoy getting washed in the shorebreak."},
    ("South", "Gathering", "Bad"):       {"name": "Ala Moana Magic Island","image":"beach27.jpg","desc":"Shallow waters and a protected manmade lagoon. Located right across thee mall, this area contains lots of grass to hold tents and bouncy houses."},

    # East
    ("East", "Surfing", "Good"):      {"name": "Wawamalu Beach Park",          "image": "beach28.jpg", "desc": "Also known as Sandys, is one of the most gnarliest beaches on the east shore. Containing heavy shorebreaks perfect for bodyboarders. Requires significant swimming ability."},
    ("East", "Surfing", "Moderate"):  {"name": "Pyramid Rock",    "image": "beach29.jpg", "desc": "Pyramid rock is located in Kaneohe, has nice views and surfing. However surfers need to be careful of rocks and strong rip currents. Sharks are also frequently seen at this location."},
    ("East", "Surfing", "Bad"):       {"name": "Kahana Bay",      "image": "beach30.jpg", "desc": "Perfect for beginner surfers due to its gentle waves. Great for long boarding. Generally empty, and sandy."},

    ("East", "Casual Swim", "Good"):      {"name": "Waimanalo Bay",      "image": "beach31.jpg", "desc": "One of the longest stretching beaches on the east side, Waimano is known for its beautiful scenery. The beach features calm and shallow sandy breaks. Beware of the many jellyfish that come to shore on windy days a couple of weeks after the full moon so plan carefully."},
    ("East", "Casual Swim", "Moderate"):  {"name": "Kailua Beack Park",         "image": "beach32.jpg", "desc": "A popular 2.5 mile white sand beach that sits along the east shore. The clear turquoise waters make this a wonderful beach to swim at. Other activities include paddleboarding, snorkeling, windsurfing, and kitesurfing. Fullmoons can create big waves."},
    ("East", "Casual Swim", "Bad"):       {"name": "Lanikai Beach",        "image": "beach33.jpg", "desc": "Lanikai is a nice scenic beach with the Mokula islands in the back. There are no facilities so bring your own gear and snacks to be safe. Activities include swimming, snorkeling, kayaking, and paddleboarding."},

    ("East", "Gathering", "Good"):      {"name": "Makapuu Beach Park",        "image": "beach34.jpg","desc":"Great for families and near the lighthouse. On calm days this beach is fun for swimming and bodyboarding. However it can get choppy and rough especially when friends are in caves for shells."},
    ("East", "Gathering", "Moderate"):  {"name": "Laielohelohe Beach Park",   "image": "beach35.jpg","desc":"Convenient amenities such as parking, restrooms, showers, and picnic spots. This beach in Laie offers a beautiful mix of soft sand and rocky shores."},
    ("East", "Gathering", "Bad"):       {"name": "Kualoa Beach Park",         "image": "beach36.jpg","desc":"Perfect for taking in the view, paddle boarding, or rowing. This beach has an amazing view of china mans hat. The shore also contains many rocks and coral containing sealife, perfect for learning."},
}

output_screens = {}
#Output logic
for key, data in beach_database.items():
    loc, act, swim = key

    frame = tk.Frame(root, bg="#D0F0FF")
    frame.place(relwidth=1, relheight=1)

    # TOP HEADER
    tk.Label(frame,
             text=f"{loc} – {act} – {swim}",
             font=("Arial", 20, "bold"),
             bg="#D0F0FF").pack(pady=10)

    # BEACH NAME
    tk.Label(frame,
             text=data["name"],
             font=("Arial", 22, "bold"),
             bg="#D0F0FF").pack(pady=10)

    # IMAGE (with fallback if missing)
    try:
        img = Image.open(data["image"])
        img = img.resize((330, 250))
        photo = ImageTk.PhotoImage(img)

        img_label = tk.Label(frame, image=photo, bg="#D0F0FF")
        img_label.image = photo
        img_label.pack(pady=10)

    except:
        tk.Label(frame,
                 text="[ Image Not Found ]",
                 font=("Arial", 14),
                 bg="#D0F0FF").pack(pady=20)

    # DESCRIPTION
    tk.Label(frame,
             text=data["desc"],
             font=("Arial", 14),
             wraplength=300,
             bg="#D0F0FF").pack(pady=20)

    
    def add_to_fav(beach_name):
        favorites.append(beach_name)
        # update listbox in case user opens favorites later
        favorites_listbox.delete(0, tk.END)
        for f in favorites:
            favorites_listbox.insert(tk.END, f)

    # ADD favorite button
    tk.Button(
        frame,
        text="Favorite This Beach",
        font=("Arial", 16),
        command=lambda beach_name=data["name"]: add_to_fav(beach_name)
    ).pack(pady=20)

    # existing back button
    tk.Button(
        frame,
        text="Back to Start",
        font=("Arial", 16),
        command=lambda: show_frame(start_screen)
    ).pack(pady=20)

    output_screens[key] = frame

#photo in screen 1
image = Image.open("beach.jpg")
image = image.resize((360, 400))
photo = ImageTk.PhotoImage(image)

tk.Label(start_screen, image=photo, bg="#6FB8FF").pack(pady=0)

#this is the text on screen 1
title = tk.Label(
    start_screen,
    text="Pick Your Perfect Beach",
    font=("Arial", 24, "bold"),
    width=30,
    bg="#F1F5F7"
)

#this is just the position of the items on screen
title.pack(pady=0)

#button on screen 1
start_btn = tk.Button(
    start_screen,
    text="Ready",
    font=("Arial", 18),
    width=12,
    command=lambda: show_frame(location_screen)
)
start_btn.pack(pady=30)

fav_btn = tk.Button(
    start_screen,
    text="View Favorites",
    font=("Arial", 18),
    width=15,
    command=lambda: show_frame(favorites_screen)
)
fav_btn.pack(pady=10)

#Screen 2
loc_label = tk.Label(
    location_screen,
    text="Choose Your Location:",
    font=("Arial", 22),
    bg="#6FB8FF"
)
loc_label.pack(pady=90)

def set_location(choice):
    user_answers["location"] = choice
    show_frame(activity_screen)

for place in locations:
    tk.Button(
        location_screen,
        text=place,
        font=("Arial", 18),
        width=12, 
        command=lambda c=place: set_location(c)).pack(pady=10)


#screen 3
tk.Label(activity_screen,
         text="Choose Activity:",
         font=("Arial", 22),
         bg="#6FB8FF").pack(pady=50)

def set_activity(choice):
    user_answers["activity"] = choice
    show_frame(swim_screen)

for act in activities:
    tk.Button(activity_screen,
              text=act,
              font=("Arial", 18),
              width=15,
              command=lambda c=act: set_activity(c)
              ).pack(pady=10)

#screen 4 slider
tk.Label(swim_screen,
         text="Swimming Ability:",
         font=("Arial", 22),
         bg="#6FB8FF").pack(pady=40)


swim_slider = tk.Scale(swim_screen,
                       from_=100, to=0,
                       orient="vertical",
                       length=300)

swim_slider.pack(pady=20)


def finalize_choice():
    val = swim_slider.get()

    # Convert slider number → swim category
    if val >= 67:
        swim_level = "Good"
    elif val >= 33:
        swim_level = "Moderate"
    else:
        swim_level = "Bad"

    user_answers["swim"] = swim_level

    screen = output_screens[
        (user_answers["location"],
         user_answers["activity"],
         user_answers["swim"])
    ]
    show_frame(screen)

tk.Button(swim_screen,
          text="Submit",
          font=("Arial", 18),
          width=12,
          command=finalize_choice
          ).pack(pady=30)


show_frame(start_screen)
root.mainloop()
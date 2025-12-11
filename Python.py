import time
import shutil
Length = 45
Width = 34
x = 234
y = 0
z = 0
k = "False"
Area = Length * Width
am_i_ready = "not yet..."
"""A fun little text-based game with slow printing and ASCII art.
this is a game where you can type in commands and get funny responses.
Type 'yea... i'm out' to exit the game.
i made some variables at the top to show you can do that in python.
i also added a special command 'starman, david bowie' that prints the lyrics to the song 'starman' by david bowie.
Enjoy!
"""

def slow_print(text, delay=0.05, newline=True):
    """Print text one character at a time."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    if newline:
        print()

def center(line, width=None):
    if width is None:
        width = shutil.get_terminal_size(fallback=(80, 24)).columns
    return line.center(width)
#this stuff is just for the ASCII art banner
def ascii_banner():
    title = "welcome to...."
    R = [
        "######  ",
        "#     # ",
        "#     # ",
        "# ####  ",
        "#  #    ",
        "#   #   ",
        "#    #  ",
    ]
    T = [
        "########",
        "   ##   ",
        "   ##   ",
        "   ##   ",
        "   ##   ",
        "   ##   ",
        "   ##   ",
    ]
    M = [
        "##     ##          #",
        "# #    # #         #",
        "#  #   #  #        #",
        "#   #  #  #        #",
        "#    # #   #       #",
        "#     ##    #       ",
        "#      #     #     #",
    ]
    gap = "   "
    lines = [R[i] + gap + T[i] + gap + M[i] for i in range(len(R))]
#this is for the speed of the ASCII art
    print()
    slow_print(center(title))
    print()
    for line in lines:
        slow_print(center(line), delay=0.002)  # faster for ASCII
    print()
#this is the main game loop
def funni_game():
    ascii_banner()
    slow_print("Welcome to rhys' TeRmAnll MaDnEsS!", delay=0.07)
    slow_print("Type 'yea... i'm out' anytime to escape the madness.\n", delay=0.04)

    while True:
        user_input = input("sooooo?: ")

        if user_input.lower() == "yea... i'm out":
            slow_print("BLEATTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT", delay=0.01)
            break
        elif user_input == "starman, david bowie":
            # ASCII header for dramatic effect
            star_ascii = [
                "   *       *   *      *   *",
                "      *          *    *   *",
                "   *  s t a r man  *     *",
                "      *              *    *",
                "   *       *   *          *"
            ]
            for line in star_ascii:
                slow_print(center(line), delay=0.01)
            print()

            # Lyrics to "Starman" by David Bowie
            # Source: https://www.azlyrics.com/lyrics/davidbowie/starman.html
            # Note: Ensure to respect copyright laws when using song lyrics.
            # Here, we are using the lyrics for educational and illustrative purposes only.
            # If you plan to use this in a public project, consider seeking permission or using a summary instead.
            # The lyrics are printed with a slower delay for dramatic effect.
            starman_text = """
[Intro]
Hey now, now
Goodbye, love

[Verse 1]
Didn't know what time it was; the lights were low- oh- oh
I leaned back on my radio- oh- oh
Some cat was layin' down some rock 'n' roll, "Lotta soul," he said
Then the loud sound did seem to fa- a- ade
Came back like a slow voice on a wave of pha-a a- ase
That weren't no DJ, that was hazy cosmic jive

[Chorus]
There's a starrrrmannnn waitin' in the sky
He'd like to come and meet us
But he thinks he'd blow our minds
There's a starrrrmannnn waitin' in the sky
He's told us not to blow it
'Cause he knows it's all worthwhile

[Post-Chorus]
He told me
"Let the children lose it
Let the children use it
Let all the children boogie"

[Verse 2]
I had to phone someone, so I picked on you- u- u
Hey, that's far out, so you heard him too- oo- oo
Switch on the TV, we may pick him up on Channel Two
Look out your window, I can see his light
If we can sparkle, he may land tonight- ght- ght
Don't tell your poppa, or he'll get us locked up in fright

[Chorus]
There's a starrrrmannnn waitin' in the sky
He'd like to come and meet us
But he thinks he'd blow our minds
There's a starrrrmannnn waitin' in the sky
He's told us not to blow it
'Cause he knows it's all worthwhile

[Post-Chorus]
He told me
"Let the children lose it
Let the children use it
Let all the children boogie"

[Chorus]
Starrrrmannnn waitin' in the sky
He'd like to come and meet us
But he thinks he'd blow our minds
There's a starrrrmannnn waitin' in the sky
He's told us not to blow it
'Cause he knows it's all worthwhile


[Post-Chorus]
He told me
"Let the children lose it
Let the children use it
Let all the children boogie"

[Outro]
La, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la
La, la, la-la, la, la, la-la

            """
            slow_print(starman_text, delay=0.1)

        if user_input == "druggie":
            slow_print("you mean Patrick Brannigan?")
            #some random ascii art i desided to make XD
        elif user_input == "starman":
            star_ascii = [
        " *   *  * 3 4  3 0 %^&5£%!!^&($%&*%& ^$$%^^^",
        " * £ $ ^    $  >< f*  £%& t 5£2%$^%£%^%B %^ ",
        "*(0 EwER )£%£$^^%&&^%$&$&$&$%&$$&^$&^$&$^&$^",
        "£%£$ STAAAAHHHHHHHHHHHHHEHEHAHELPPPPP MEEEEE",
        "%^&*^%$%^&*&^%^&*(&^%&*(&^%^&*(*&^&*(*&^&))))"
        ]
            for line in star_ascii:
                slow_print(center(line), delay=0.01)
#now this is RTM (Rhys' Termanll Madness)
#Murder drones is a cool show btw
#Murder Drones is a show on youtube by glitch productions and made by Liam Vickers
#it's a good show
#maybie check it out?
            print()
        elif user_input == "Jim":
            slow_print("Jim: wsg lad wana head for a snac?")
        elif user_input == "Jim_snac_Option = start":
            slow_print("you went for a snac with jim!")
            #OI dis is N
        elif user_input == "N":
            slow_print("Hi! i'm serial desagnation N, nice to meet you!")
        elif user_input == "obama have dih":
            slow_print("ba ba ba baba baaa ba ba baba ba ba baaaa")
        elif user_input == "hitler did nothing wrong":
            slow_print("the fuck is wrong with you?.")
        elif user_input == "is this the crusty crab?":
            slow_print("NO THIS IS PATRICK")
        elif user_input == "spider":
            slow_print("Jim: AHHHHHHHH SPIDER!!!!!!!")
        #and dis is Usi
        elif user_input == "Usi":
            slow_print("BITE ME!")
        elif user_input == "uhh what do i put here again?":
            slow_print("uhh what do i put here again? ahh qestion")
        elif user_input == "oh my god... YOU KILLED KENNY!":
            slow_print("going on down to south park gona have myself a time")
        elif user_input == "who is gerrald the cat?":
            slow_print("the man himself...")
        elif user_input == "villiant hero":
            slow_print("that was the greatest plan...")
        elif user_input == "system_faliure":
            slow_print("Enter password on next boot.")
        elif user_input == "socuments":
            slow_print("STARTING: SYSTEM_FAILURE. . . DRONES AFFECTED: 112873497148914718347234")
        elif user_input == "67":
            slow_print("I  A M   C O M M I N G  F O R  Y O U...")
        elif user_input == "tyrinoass":
            slow_print("erm what the sigma?")
        elif user_input == "tyrion":
            slow_print("oh HELL NAH, I'M OUT")
        elif user_input == "skibidi toilet":
            slow_print("who are you? Tyrion?")
        elif user_input == "pepe un kake in pepekaka land":
            slow_print("AHHHHHHHHHHHHHH")
        elif user_input == "tung tung tung sahur":
            slow_print("nope nope... just nope u little BITCH")
        elif user_input == "doyouknowdaway":
            slow_print("that stupid red edukuna for fuck sake...")
        elif user_input == "I'M A GOOFY GOOBER!":
            slow_print("ROCK! YOU'RE A GOOFY GOOBER! ROCK!")
        elif user_input == "only one of us can win":
            slow_print("uh pin... wrong finger")
        elif user_input == "hur hur hurhur hur hur":
            slow_print("feddy fadbar")
        elif user_input == "AAAGH!":
            slow_print("AAAGH!")
        elif user_input == "Were the bloddy hell have you been?":
            slow_print("toilet...")
        elif user_input == "sabastian?":
            slow_print("I GUES YOUR FEALING THE P P P P PREASURE AHAHHAHAHAHAHAHAHAHAHAAHHAHA ,*sigh* i should kill myself")
        elif user_input == "what do i choose? WHAT DO I CHOOSE???":
            slow_print("uhh maybie Art, Graphics and engi? arent you thinking that?")
        elif user_input == "well yea... but, but...":
            slow_print("JUST CHOOSE THEM YOU FUCKING CRACKHEAD AAHHHHHHHHHHHHHHHHHHHHHHHHHHH")
        elif user_input == "STOP PUTTING PRESSURE ON ME!":
            slow_print("I'M CHOOSING IT FOR YOU THEN")
        elif user_input == "I GOT THE POWAR":
            slow_print("ahh Tesco... 'every little helps'")
        elif user_input == "hey.. just asking, what is 'unknown_download'?":
            slow_print("uoy pelh ll'i")
        elif user_input == "giggle i am so naughty":
            slow_print("AGH CYN!")
        elif user_input == "SEWH":
            slow_print("you mean? 'Something Evil Will Happen' THE BEST GAME EVAHHHHHHHHH! although i should save up for that emote...")
        elif user_input == "what about Adrenilene?":
            slow_print("well yea.. but it's getting an upd, uknow?")
        elif user_input == "bla blabla bloooo":
            slow_print("blblblblblblblblbl")
        elif user_input == "NEW_LINE":
            slow_print("......................................................................................................................................................")
        elif user_input == "is it a spooky month?":
            slow_print ("IT IS A SPOKY MONTH!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!11111!!!!11!")
        elif user_input == "dude guess what?":
            slow_print ("what?")
        elif user_input == "good guess":
            slow_print ("kys...")
        elif user_input == "just another day,":
            slow_print ("throw your cares away, in hand out hand with me! just another day have another day of keeping our company!")
        elif user_input == "dih have obama":
            slow_print ("dih have obama! ab ab abab ab abbbab ab ab ab ab ab abab aaaa")
        elif user_input == "poo":
            slow_print ("hehe poo")
        elif user_input == "dih smeller 200":
            slow_print ("this is starting to become stupid")
        elif user_input == "bla bla bla bla blooo":
            slow_print("ah blblblblblblblblblblblblbblblblblblblblblb")
        elif user_input == "i got the heebie jeebies!":
            slow_print("womp womp skil issue on you heheh L+ratio 'MOM GET THE CAMERA' MOAWIIIIIIIII")
        elif user_input == "daum what u think abt VS code?":
            slow_print("yea it's preatty cool if you ask me")
            slow_print("preatty good for this game now!")
        #this is the part where i show you can do variables in python
        #peatty cool huh?
        elif user_input == ("u know you can do Variables in this right?"):
            slow_print("OH YEA I DO CHECK THIS OUT!")
            slow_print("so on top i have a bunch of variables and if i print them look what happenes!")
            print(Length)
            print(Width)
            print(x)
            print(y)
            print(z)
            print(k)
            print(Area)
            slow_print("and if i do this...")
            print(type(Length))
            print(type(Width))
            print(type(x))
            print(type(y))
            print(type(z))
            print(type(k))
            print(type(Area))
            slow_print("it tells me what type of variable it is!")
            slow_print("Length and Width are integers, x is an integer, y and z are both floats and k is a string!")
            slow_print("pretty cool huh?")
        elif user_input == "jim moment":
            slow_print("total jim moment")
        elif user_input == "am i ready?":
            slow_print(am_i_ready)
        elif user_input == "hatsune miku":
            slow_print("miku moment")
        elif user_input == "what's a Variable?":
            slow_print("a variable is a way to store data in a program, like a number or a word.")
            slow_print("you can use variables to make your code more readable and easier to understand.")
            slow_print("for example, instead of writing '45 * 34' every time you want to calculate the area of a rectangle, you can store the length and width in variables and use them like this: 'Length * Width'")
            slow_print("this makes it clear what the numbers represent and makes it easier to change them later if needed.")
            slow_print("you can also use variables to store different types of data, like integers, floats, strings, and more.")
            slow_print("for example, in this game i have variables like Length and Width which are integers, x which is an integer, y and z which are floats, and k which is a string.")
            slow_print("and i also have a variable called Area which is the result of multiplying Length and Width.")
            slow_print("so variables are a very useful concept in programming and i hope this helps you understand them better!")
            slow_print("how did i get that out of me?")
        elif user_input == "ham burger cheese burger big mac wopper":
            slow_print("bergur queen")
        elif user_input == "nea nea nea ne nea":
            slow_print("life, is roblox")
        elif user_input == "what is roblox?":
            slow_print("Roblox is full of p3dos, thats all ill say")
            slow_print("T.E: give them the actuall fucking response you bitch")
            slow_print("MAYN SYBAU")
            slow_print("T.E: NO YOU SYBAU")
            slow_print("AAGH")
            slow_print("T.E: KYS")
            slow_print("agh i give up")
        elif user_input == "Ms.McEvoy":
            slow_print("the graphics teacher?")
            slow_print("heh she's cool")
        elif user_input == "any more cool stuff you can do with variables?":
            slow_print("uhuh!")
            slow_print("ok so if you have a variable that you want in a text area just put a , after the quotation marks, add the variables and BOOM they're in the same line")
            slow_print("and if you want variables together you place 'VARIABLE_1 = VARIABLE_2*VARIABLE_3")
            slow_print("and then you have mulitlacation in python!")
            slow_print("here's a cool one i made called 'cords' its the x,y and z variables multiplyed together")
        else:
            slow_print("uhh wha?")


if __name__ == '__main__':
    funni_game()
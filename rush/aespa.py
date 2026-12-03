# List
songs = [
    "whiplash",
    "dirty work",
    "rich man",
    "lemonade",
    "kiss n tell"
]

# Dictionary
ratings = {}


# DEF 1
def welcome():
    print("Welcome to aespa Title Tracks Rating!")


# DEF 2
def show_songs():
    print("\nAvailable aespa Title Tracks:")
    for song in songs:
        print("-", song)


# DEF 3 (Parameter 1 and Return 1)
def rate_song(song):
    score = int(input("Give your rating (0-10): "))
    if score >= 0 and score <= 10:
        ratings[song] = score
        return score
    else:
        print("ningning dont like it!")
        print("karina dont like it!")
        print("winter dont like it!")
        print("giselle dont like it!")
        return None
    
# DEF 4
def goodbye():
    print("\nYour aespa ratings:")
    if not ratings:
        print("You haven't rated any songs yet.")
    
    else :
        for song in ratings:
            print(song, "=", ratings[song], "/ 10")
            print("Thank you for rating aespa!")


# Main Program
welcome()
show_songs()

while True:
    song = input("\nEnter a song to rate (or exit): ").strip().lower()

    if song == "exit":
        goodbye()
        break

    elif song in songs:
        if song in ratings:
            print("You have already rate this Song!")
            
            while True:
                choice = input("Do you want to rate again? (yes/no): ").strip().lower()

                if choice == "yes":
                    score = rate_song(song)
                    if score is not None:
                        print("Your score is updated!")
                    break 
                
                elif choice == "no":
                    print("Keep your previous rating!")
                    break
                
                else:
                    print("aespa will find you... just enter 'yes' or 'no'.")
        
        else:
            score = rate_song(song)
            if score is not None:
                print("You rated", song, score, "/ 10")
   
    else:
        print("Do aespa sing this song? Please try again.")

import json
""" Json  ak lightweight data  format he jo data ko store aur exchange karne ke leye use hota he  json ak lightweight data format he jo data ko store aur exchange karne ke liye kam atka he {variable ko syring me convert karn ya  string ko json me convert karna }  """
youtube = 'youtube.json'


def load_data():
    try:
        with open(youtube, 'r')as file:
            test = json.load(file)
            return test
    except FileNotFoundError:
        return []
 # file ka data string ke form me agaya
  # json .load ka matlab data ko losd karo


def save_data_helper(videos):
    with open(youtube, 'w') as file:
        json.dump(videos, file)
        """ json .dump ka matlab sara data lelo file ke ander ye do parameter  leta he ak (1,kya lena he ,2, kya se lena he  )"""


def list_all_video(videos):
    print('\n')
    print('*' * 70)
    for index, video in enumerate(videos, start=1):
        print(f" {index} :{video['name']}, Duration :{video['time']} ")

    print('\n')
    print('*' * 70)


def add_video(videos):
    name = input('Enter video name : ')
    time = input('Enter video time : ')
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)


def update_video(videos):
    list_all_video(videos)
    index = int(input("Enter the video number to the update "))
    # if index >= 1 and index <= len(videos):
    # Dono bilkul same kaam karte hain ✅
    # if 1 <= index <= len(videos):
    if index >= 1 and index <= len(videos):
        name = input('Enter the video name ')
        time = input('Enter the video time ')
        videos[index-1] = {'name': name, 'time': time}
        save_data_helper(videos)
    else:
        print("Invaild index selected")


def delete_video(videos):
    list_all_video(videos)
    index = int(input('Enter the video number to be deleted'))
    # if 1 <= index < len(videos):
    if index >= 1 and index < len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print('Invalid Video index selected')


def main():
    videos = load_data()
    while True:
        print("\n Youtube Manger App | choose an option .")
        print("1 List all youtube videos .")
        print("2 Add a Youtube Video.")
        print("3 Update a youtube video details.")
        print("4 Delete a Youtube video.")
        print("5 Exit the App")
        choice = input("Enter your choice : ")
        print(videos)

        match choice:
            case '1':
                list_all_video(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid number ")


""" main() ye call karne ka tareka
  ye call karne ka tareka is pata  chalta he
   main point  ye hi"""

if __name__ == "__main__":
    main()

class Song:
    def __init__(self, name, next=None):
        self.name = name
        self.next = next
    def say_name(self):
        print(self.name)

def print_playlist(head):
    curr = head
    while curr is not None:
        curr.say_name()
        curr = curr.next

def remove(head, name):
    curr = head
    while curr.next is not None:
        if curr.next.name == name:
            curr.next = curr.next.next
            return
        curr = curr.next

head = Song("Playlist:")
curr = head

while True:
    cmd = input("show || remove || song title: ")

    if cmd == "show":
        print_playlist(head)
    elif cmd == "remove":
        target = input("What song do you want to remove? ")
        remove(head, target)
    else:
        curr.next = Song(cmd)
        curr = curr.next
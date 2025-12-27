class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")

    def display_timeline(self):
        print(f"{self.username}")
        print("Timeline:")
        for i, post in enumerate(self.posts, start=1):
            print(f"{i}. {post}")

def main():
    user = SocialMediaProfile("jankowalski")

    user.add_post("Witaj, świecie!")
    user.add_post("Świetnie spędziliśmy dzień w parku!")
    user.add_post("Co tam, Natalie? Jak się masz?")

    user.display_timeline()
    print(f"Number of posts: {len(user.posts)}")


if __name__ == "__main__":
    main()


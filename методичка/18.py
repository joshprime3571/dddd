from datetime import datetime

class Post:
    def __init__(this, author, text):
        this.author = author
        this.text = text
        this.likes = 0
        this.m_nHarshWords = 0
        this.publish_time = datetime.now()
        this.comments = []

    def add_like(this):
        this.likes += 1

    def __str__(this):
        return (f"Публикация от автора {this.author} датированная {this.publish_time.strftime('%a')}\n"
                f"Нравится {this.likes} пользователям\n"
                f"Текст публикации: {this.text}\n"
                f"Количество комментариев к публикации: {len(this.comments)}")

if __name__ == "__main__":
    post = Post("epic", "Привет! Это мой первый пост.")
    post.add_like()
    post.add_like()
    print(post)
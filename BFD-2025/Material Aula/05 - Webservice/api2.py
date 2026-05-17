import requests

def getComentarios(post_id):
    url = f"https://jsonplaceholder.typicode.com/comments?postId={post_id}"
    try:
        response = requests.get(url)
        return response.json()
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return []

def formataComentario(comment):
    return (
        f"\nID do Comentário: {comment['id']}\n"
        f"Post ID: {comment['postId']}\n"
        f"Nome: {comment['name']}\n"
        f"Email: {comment['email']}\n"
        f"Comentário:\n{comment['body']}\n"
    )

def main():
    post_id = 1
    comments = getComentarios(post_id)
    print(f"\nComentários do Post {post_id}:\n" + "-"*40)
    for comment in comments:
        print(formataComentario(comment))
        print("-"*40)

if __name__ == "__main__":
    main()
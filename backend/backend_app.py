from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This will enable CORS for all routes

POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]


@app.route('/api/posts', methods=['GET'])
def get_posts():
    sort_by = request.args.get('sort', None)
    direction = request.args.get('direction', 'asc')

    sorted_posts = list(POSTS)

    if sort_by in ['title', 'content']:
        sorted_posts.sort(key=lambda post: post[sort_by], reverse=direction.lower() == 'desc')

    return jsonify(sorted_posts)

@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.get_json()

    if data is None:
        return "Bad request", 400
    title = data.get('title')
    if title is None:
        return "Bad request. Title is missing", 400
    content = data.get('content')
    if content is None:
        return "Bad request. Content is missing", 400
    if POSTS == []:
        highest_id = 0
    else:
        highest_id = max(POSTS, key=lambda post: post['id'])['id']
    POSTS.append({"id": highest_id + 1, "title": title, "content": content})
    return jsonify(data), 201

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    for post in POSTS:
        if post['id'] == post_id:
            POSTS.remove(post)
            return jsonify({"message": f"Post with id {post_id} deleted successfully"}), 200
    return jsonify({"message": "Post not found"}), 404

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    data = request.get_json()
    for post in POSTS:
        if post['id'] == post_id:
            post.update({"id": post_id, "title": post["title"], "content": post["content"]})
            return jsonify(post), 200

@app.route('/api/posts/search', methods=['GET'])
def search_posts():
    search_title = request.args.get('title')
    search_content = request.args.get('content')

    if search_title or search_content:
        search_title_lower = search_title.lower() if search_title else ""
        search_content_lower = search_content.lower() if search_content else ""
        return jsonify(list(filter(lambda post: search_title_lower in post['title'].lower() or search_content_lower in post['content'].lower(), POSTS)))
    return jsonify(
        list(filter(lambda post: query.lower() in post['title'].lower() or query.lower() in post['content'].lower(), POSTS))
    )

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5002, debug=True)

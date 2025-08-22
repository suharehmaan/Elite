from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
from datetime import datetime
from werkzeug.utils import secure_filename
import uuid

app = Flask(__name__)
CORS(app)

# Configuration for Vercel
app.config['UPLOAD_FOLDER'] = '/tmp/uploads'  # Use /tmp for Vercel
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Blog data file (use /tmp for Vercel)
BLOG_DATA_FILE = '/tmp/blogs.json'

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_blogs():
    """Load blogs from JSON file"""
    if os.path.exists(BLOG_DATA_FILE):
        with open(BLOG_DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_blogs(blogs):
    """Save blogs to JSON file"""
    with open(BLOG_DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(blogs, f, indent=2, ensure_ascii=False)

@app.route('/api/blogs', methods=['GET'])
def get_blogs():
    """Get all blogs"""
    try:
        blogs = load_blogs()
        return jsonify({'success': True, 'blogs': blogs})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs/<blog_id>', methods=['GET'])
def get_blog(blog_id):
    """Get a specific blog by ID"""
    try:
        blogs = load_blogs()
        blog = next((b for b in blogs if b['id'] == blog_id), None)
        if blog:
            return jsonify({'success': True, 'blog': blog})
        else:
            return jsonify({'success': False, 'error': 'Blog not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs', methods=['POST'])
def create_blog():
    """Create a new blog"""
    try:
        # Check if the post request has the file part
        if 'featured_image' not in request.files:
            return jsonify({'success': False, 'error': 'No featured image provided'}), 400
        
        file = request.files['featured_image']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            filename = secure_filename(file.filename)
            file_extension = filename.rsplit('.', 1)[1].lower()
            unique_filename = f"{uuid.uuid4().hex}.{file_extension}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            
            # Get form data
            title = request.form.get('title', '')
            content = request.form.get('content', '')
            excerpt = request.form.get('excerpt', '')
            author = request.form.get('author', 'Admin')
            tags = request.form.get('tags', '').split(',') if request.form.get('tags') else []
            
            if not title or not content:
                return jsonify({'success': False, 'error': 'Title and content are required'}), 400
            
            # Create blog object
            blog = {
                'id': str(uuid.uuid4()),
                'title': title,
                'content': content,
                'excerpt': excerpt,
                'author': author,
                'tags': [tag.strip() for tag in tags if tag.strip()],
                'featured_image': f'/api/uploads/{unique_filename}',
                'created_at': datetime.now().isoformat(),
                'updated_at': datetime.now().isoformat(),
                'published': True
            }
            
            # Save to blogs list
            blogs = load_blogs()
            blogs.append(blog)
            save_blogs(blogs)
            
            return jsonify({'success': True, 'blog': blog, 'message': 'Blog created successfully'})
        else:
            return jsonify({'success': False, 'error': 'Invalid file type'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs/<blog_id>', methods=['PUT'])
def update_blog(blog_id):
    """Update an existing blog"""
    try:
        blogs = load_blogs()
        blog_index = next((i for i, b in enumerate(blogs) if b['id'] == blog_id), None)
        
        if blog_index is None:
            return jsonify({'success': False, 'error': 'Blog not found'}), 404
        
        blog = blogs[blog_index]
        
        # Update fields
        if 'title' in request.form:
            blog['title'] = request.form['title']
        if 'content' in request.form:
            blog['content'] = request.form['content']
        if 'excerpt' in request.form:
            blog['excerpt'] = request.form['excerpt']
        if 'author' in request.form:
            blog['author'] = request.form['author']
        if 'tags' in request.form:
            blog['tags'] = [tag.strip() for tag in request.form['tags'].split(',') if tag.strip()]
        if 'published' in request.form:
            blog['published'] = request.form['published'].lower() == 'true'
        
        # Handle featured image update
        if 'featured_image' in request.files:
            file = request.files['featured_image']
            if file.filename != '' and allowed_file(file.filename):
                # Delete old image if exists
                old_image_path = blog['featured_image'].replace('/api/uploads/', '')
                old_image_path = os.path.join(app.config['UPLOAD_FOLDER'], old_image_path)
                if os.path.exists(old_image_path):
                    os.remove(old_image_path)
                
                # Save new image
                filename = secure_filename(file.filename)
                file_extension = filename.rsplit('.', 1)[1].lower()
                unique_filename = f"{uuid.uuid4().hex}.{file_extension}"
                file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
                file.save(file_path)
                blog['featured_image'] = f'/api/uploads/{unique_filename}'
        
        blog['updated_at'] = datetime.now().isoformat()
        
        # Save updated blogs
        save_blogs(blogs)
        
        return jsonify({'success': True, 'blog': blog, 'message': 'Blog updated successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs/<blog_id>', methods=['DELETE'])
def delete_blog(blog_id):
    """Delete a blog"""
    try:
        blogs = load_blogs()
        blog = next((b for b in blogs if b['id'] == blog_id), None)
        
        if not blog:
            return jsonify({'success': False, 'error': 'Blog not found'}), 404
        
        # Delete featured image
        if blog['featured_image']:
            image_path = blog['featured_image'].replace('/api/uploads/', '')
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_path)
            if os.path.exists(image_path):
                os.remove(image_path)
        
        # Remove blog from list
        blogs = [b for b in blogs if b['id'] != blog_id]
        save_blogs(blogs)
        
        return jsonify({'success': True, 'message': 'Blog deleted successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/upload-image', methods=['POST'])
def upload_image():
    """Upload a single image"""
    try:
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_extension = filename.rsplit('.', 1)[1].lower()
            unique_filename = f"{uuid.uuid4().hex}.{file_extension}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            
            return jsonify({
                'success': True, 
                'filename': unique_filename,
                'url': f'/api/uploads/{unique_filename}'
            })
        else:
            return jsonify({'success': False, 'error': 'Invalid file type'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs/search', methods=['GET'])
def search_blogs():
    """Search blogs by title, content, or tags"""
    try:
        query = request.args.get('q', '').lower()
        if not query:
            return jsonify({'success': False, 'error': 'Search query required'}), 400
        
        blogs = load_blogs()
        results = []
        
        for blog in blogs:
            if (query in blog['title'].lower() or 
                query in blog['content'].lower() or 
                any(query in tag.lower() for tag in blog['tags'])):
                results.append(blog)
        
        return jsonify({'success': True, 'blogs': results, 'count': len(results)})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/blogs/tags/<tag>', methods=['GET'])
def get_blogs_by_tag(tag):
    """Get blogs by specific tag"""
    try:
        blogs = load_blogs()
        tagged_blogs = [b for b in blogs if tag.lower() in [t.lower() for t in b['tags']]]
        
        return jsonify({'success': True, 'blogs': tagged_blogs, 'tag': tag})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get blog statistics"""
    try:
        blogs = load_blogs()
        total_blogs = len(blogs)
        published_blogs = len([b for b in blogs if b['published']])
        draft_blogs = total_blogs - published_blogs
        
        # Get unique tags
        all_tags = []
        for blog in blogs:
            all_tags.extend(blog['tags'])
        unique_tags = list(set(all_tags))
        
        stats = {
            'total_blogs': total_blogs,
            'published_blogs': published_blogs,
            'draft_blogs': draft_blogs,
            'total_tags': len(unique_tags),
            'tags': unique_tags
        }
        
        return jsonify({'success': True, 'stats': stats})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Vercel requires this
app.debug = True

if __name__ == '__main__':
    app.run()

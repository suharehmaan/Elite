# Elite HomeCare Blog Management Backend

A Flask-based backend API for managing blog posts with featured images for the Elite HomeCare website.

## Features

- **Blog Management**: Create, read, update, and delete blog posts
- **Image Upload**: Support for featured images with automatic file handling
- **Search & Filter**: Search blogs by title, content, or tags
- **Category Management**: Organize blogs by tags and categories
- **Admin Interface**: User-friendly admin panel for content management
- **RESTful API**: Clean API endpoints for frontend integration

## Requirements

- Python 3.7+
- Flask 3.1.0
- Flask-CORS 4.0.0
- Pillow 11.1.0
- python-dotenv 1.1.1

## Installation

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the server:**
   ```bash
   python start.py
   ```

   Or alternatively:
   ```bash
   python app.py
   ```

## API Endpoints

### Blog Management

- `GET /api/blogs` - Get all blogs
- `GET /api/blogs/<id>` - Get specific blog
- `POST /api/blogs` - Create new blog
- `PUT /api/blogs/<id>` - Update existing blog
- `DELETE /api/blogs/<id>` - Delete blog

### Search & Filter

- `GET /api/blogs/search?q=<query>` - Search blogs
- `GET /api/blogs/tags/<tag>` - Get blogs by tag
- `GET /api/stats` - Get blog statistics

### File Upload

- `POST /api/upload-image` - Upload single image
- `GET /static/uploads/<filename>` - Serve uploaded files

## Admin Panel

Access the admin interface at: `http://localhost:5000/admin.html`

### Admin Features

- **Dashboard**: View blog statistics and overview
- **Create Blog**: Add new blog posts with featured images
- **Edit Blog**: Modify existing blog content and images
- **Delete Blog**: Remove blogs and associated images
- **Search & Filter**: Find and organize blog content
- **Image Management**: Handle featured images and previews

## File Structure

```
backend/
├── app.py              # Main Flask application
├── start.py            # Startup script
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── admin.html         # Admin interface
├── blogs.json         # Blog data storage
└── static/
    └── uploads/       # Image upload directory
```

## Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
FLASK_ENV=development
FLASK_DEBUG=1
UPLOAD_FOLDER=static/uploads
MAX_CONTENT_LENGTH=16777216
```

### File Upload Settings

- **Max file size**: 16MB
- **Allowed formats**: PNG, JPG, JPEG, GIF, WEBP
- **Upload directory**: `static/uploads/`

## Usage Examples

### Creating a Blog Post

```javascript
const formData = new FormData();
formData.append('title', 'Health Tips for Seniors');
formData.append('content', 'Regular exercise is important...');
formData.append('excerpt', 'Essential health tips for senior citizens');
formData.append('author', 'Dr. Smith');
formData.append('tags', 'health, senior, exercise');
formData.append('featured_image', imageFile);

fetch('http://localhost:5000/api/blogs', {
    method: 'POST',
    body: formData
});
```

### Searching Blogs

```javascript
fetch('http://localhost:5000/api/blogs/search?q=health')
    .then(response => response.json())
    .then(data => console.log(data.blogs));
```

### Getting Blog Statistics

```javascript
fetch('http://localhost:5000/api/stats')
    .then(response => response.json())
    .then(data => console.log(data.stats));
```

## Frontend Integration

The backend is designed to work seamlessly with the existing Elite HomeCare website. The blog.html page automatically integrates with the API to display dynamic content.

### Key Integration Points

1. **Blog Display**: Automatically loads blogs from the API
2. **Search Functionality**: Real-time search across all blog content
3. **Category Filtering**: Filter blogs by tags and categories
4. **Responsive Design**: Works on all device sizes

## Security Features

- **File Validation**: Only allows image file uploads
- **Secure Filenames**: Generates unique filenames to prevent conflicts
- **CORS Support**: Configured for frontend integration
- **Error Handling**: Comprehensive error handling and validation

## Development

### Running in Development Mode

```bash
python start.py
```

The server will start with:
- Debug mode enabled
- Auto-reload on file changes
- Detailed error messages
- CORS enabled for frontend development

### Testing the API

You can test the API endpoints using tools like:
- **Postman**: For API testing
- **cURL**: For command-line testing
- **Browser**: For GET requests

### Example cURL Commands

```bash
# Get all blogs
curl http://localhost:5000/api/blogs

# Get blog statistics
curl http://localhost:5000/api/stats

# Search blogs
curl "http://localhost:5000/api/blogs/search?q=health"
```

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py` or `start.py`
2. **Image upload fails**: Check file size and format
3. **CORS errors**: Ensure Flask-CORS is properly installed
4. **File permissions**: Ensure the upload directory is writable

### Logs

Check the console output for detailed error messages and debugging information.

## Deployment

### Production Considerations

- Disable debug mode
- Use a production WSGI server (Gunicorn, uWSGI)
- Set up proper environment variables
- Configure reverse proxy (Nginx, Apache)
- Implement proper logging
- Set up database for production use

### Environment Variables for Production

```env
FLASK_ENV=production
FLASK_DEBUG=0
UPLOAD_FOLDER=/path/to/uploads
MAX_CONTENT_LENGTH=16777216
```

## Support

For issues or questions:
1. Check the console logs for error messages
2. Verify all dependencies are installed
3. Ensure the upload directory has proper permissions
4. Check that the API endpoints are accessible

## License

This project is part of the Elite HomeCare website and is proprietary software.

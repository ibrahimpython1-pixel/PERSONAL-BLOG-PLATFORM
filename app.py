from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-123456'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'signin'

# ==================== MODELS ====================

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    blogs = db.relationship('Blog', backref='author', lazy=True)
    memories = db.relationship('Memory', backref='author', lazy=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Blog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

class Memory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(500))
    memory_date = db.Column(db.DateTime, nullable=False)
    mood = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# ==================== LOGIN MANAGER ====================

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==================== BLOG ROUTES ====================

@app.route('/')
def index():
    blogs = Blog.query.order_by(Blog.created_at.desc()).all()
    return render_template('index.html', blogs=blogs)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return redirect(url_for('signup'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return redirect(url_for('signup'))
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Account created successfully! Please sign in.', 'success')
        return redirect(url_for('signin'))
    
    return render_template('signup.html')

@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash('Logged in successfully!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('signin.html')

@app.route('/dashboard')
@login_required
def dashboard():
    user_blogs = Blog.query.filter_by(user_id=current_user.id).order_by(Blog.updated_at.desc()).all()
    return render_template('dashboard.html', blogs=user_blogs)

@app.route('/blog/create', methods=['GET', 'POST'])
@login_required
def create_blog():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        blog = Blog(
            title=title,
            content=content,
            user_id=current_user.id
        )
        db.session.add(blog)
        db.session.commit()
        
        flash('Blog post created successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('create_blog.html')

@app.route('/blog/edit/<int:blog_id>', methods=['GET', 'POST'])
@login_required
def edit_blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    
    if blog.user_id != current_user.id:
        flash('You can only edit your own blogs!', 'error')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        blog.title = request.form.get('title')
        blog.content = request.form.get('content')
        blog.updated_at = datetime.utcnow()
        db.session.commit()
        
        flash('Blog updated successfully!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('edit_blog.html', blog=blog)

@app.route('/blog/delete/<int:blog_id>')
@login_required
def delete_blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    
    if blog.user_id != current_user.id:
        flash('You can only delete your own blogs!', 'error')
        return redirect(url_for('dashboard'))
    
    db.session.delete(blog)
    db.session.commit()
    
    flash('Blog deleted successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/blog/view/<int:blog_id>')
def view_blog(blog_id):
    blog = Blog.query.get_or_404(blog_id)
    return render_template('view_blog.html', blog=blog)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

# ==================== MEMORY ROUTES ====================

@app.route('/memories')
def memories():
    all_memories = Memory.query.order_by(Memory.created_at.desc()).all()
    return render_template('memories.html', memories=all_memories)

@app.route('/memories/add', methods=['GET', 'POST'])
@login_required
def add_memory():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        image_url = request.form.get('image_url')
        memory_date = datetime.strptime(request.form.get('memory_date'), '%Y-%m-%d')
        mood = request.form.get('mood')
        
        memory = Memory(
            title=title,
            description=description,
            image_url=image_url,
            memory_date=memory_date,
            mood=mood,
            user_id=current_user.id
        )
        db.session.add(memory)
        db.session.commit()
        
        flash('Memory saved successfully! 💾', 'success')
        return redirect(url_for('memories'))
    
    return render_template('add_memory.html')

@app.route('/memories/edit/<int:memory_id>', methods=['GET', 'POST'])
@login_required
def edit_memory(memory_id):
    memory = Memory.query.get_or_404(memory_id)
    
    if memory.user_id != current_user.id:
        flash('You can only edit your own memories!', 'error')
        return redirect(url_for('memories'))
    
    if request.method == 'POST':
        memory.title = request.form.get('title')
        memory.description = request.form.get('description')
        memory.image_url = request.form.get('image_url')
        memory.memory_date = datetime.strptime(request.form.get('memory_date'), '%Y-%m-%d')
        memory.mood = request.form.get('mood')
        db.session.commit()
        
        flash('Memory updated successfully!', 'success')
        return redirect(url_for('memories'))
    
    return render_template('edit_memory.html', memory=memory)

@app.route('/memories/delete/<int:memory_id>')
@login_required
def delete_memory(memory_id):
    memory = Memory.query.get_or_404(memory_id)
    
    if memory.user_id != current_user.id:
        flash('You can only delete your own memories!', 'error')
        return redirect(url_for('memories'))
    
    db.session.delete(memory)
    db.session.commit()
    
    flash('Memory deleted!', 'success')
    return redirect(url_for('memories'))

@app.route('/memories/view/<int:memory_id>')
def view_memory(memory_id):
    memory = Memory.query.get_or_404(memory_id)
    return render_template('view_memory.html', memory=memory)

# ==================== MAIN ====================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
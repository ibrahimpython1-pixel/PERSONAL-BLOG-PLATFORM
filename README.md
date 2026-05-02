# 📝 MyBlogs - Personal Blogging Platform

![MyBlogs](https://img.shields.io/badge/MyBlogs-v1.0-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)
![License](https://img.shields.io/badge/License-MIT-red)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

**MyBlogs** is a full-stack personal blogging platform built with **Python Flask**. Publish your passions, save your memories, and share your stories with the world. Whether sharing your expertise, breaking news, or whatever's on your mind, you're in good company on MyBlogs.

---

## 🚀 About The Project

MyBlogs is a complete blogging solution that allows users to create, edit, delete, and manage their blog posts with ease. The platform features a beautiful dark-themed user interface, secure user authentication, a dedicated memories section for saving precious moments, and professional article viewing pages with reading time calculation.

Built with Flask and SQLite, this project demonstrates full CRUD operations, user session management, responsive web design, and modern UI/UX principles. The application is perfect for anyone looking to start their own personal blog or learn Flask web development.

---

## ✨ Features

### 📝 Blog Management
- **Create Posts** - Write and publish blog posts with title and content
- **Read Posts** - Beautiful article view page with author info sidebar
- **Update Posts** - Edit your published blog posts anytime
- **Delete Posts** - Remove unwanted posts with confirmation
- **Reading Time** - Auto-calculated reading time for each article
- **Markdown Support** - Use #, ##, ### for headings in your content
- **Dashboard** - Manage all your posts from one place
- **Public Feed** - Latest blog posts displayed on homepage

### 💾 Memories Section
- **Save Memories** - Store your precious moments with details
- **Mood Tracking** - Choose from 6 moods (Happy, Nostalgic, Grateful, Excited, Peaceful, Thoughtful)
- **Photo Support** - Add image URLs to your memories
- **Memory View Page** - Dedicated page to relive your memories
- **Date Tracking** - Record both memory date and save date
- **Memory Collection** - Browse all saved memories in a beautiful grid

### 👤 User Authentication
- **Secure Signup** - Create account with username, email, and password
- **Password Hashing** - All passwords encrypted with Werkzeug
- **Login System** - Secure session management with Flask-Login
- **User Dashboard** - Personal space to manage your content
- **Owner Controls** - Only content owners can edit or delete

### 🎨 Modern UI/UX
- **Responsive Design** - Works perfectly on mobile, tablet, and desktop
- **Dark Theme** - Custom color palette with navy, slate, and purple tones
- **Floating Animations** - Engaging animated elements on memories page
- **Modal Popups** - Privacy Policy, Terms of Service, and Contact Us in modals
- **Professional Footer** - Quick links, support info, and copyright
- **Font Awesome Icons** - Beautiful icons throughout the interface
- **Google Fonts** - Clean Inter font family for better readability

### 🔒 Privacy & Legal
- **Privacy Policy Modal** - Detailed privacy information
- **Terms of Service Modal** - Complete terms and conditions
- **Contact Form** - Reach out directly from the website
- **Email Support** - Direct email link for assistance

---

## 🎨 Color Theme

| Color Name | Hex Code | Usage |
|------------|----------|-------|
| Dark Navy | `#0E131F` | Header, Footer, Hero Backgrounds |
| Slate Blue | `#38405F` | Gradient Backgrounds, Card Borders |
| Muted Purple | `#59546C` | Buttons, Links, Accents, Highlights |
| Cool Gray | `#8B939C` | Text, Icons, Secondary Elements |

---

## 🛠️ Technologies Used

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Programming Language |
| **Flask** | 3.0.0 | Web Framework |
| **Flask-SQLAlchemy** | 3.1.1 | Database ORM & Management |
| **Flask-Login** | 0.6.3 | User Session Management |
| **Werkzeug** | 3.0.1 | Password Hashing & Security |
| **SQLite** | - | Database Storage |
| **HTML5** | - | Structure & Content |
| **CSS3** | - | Styling & Animations |
| **JavaScript** | - | Modals & Interactivity |
| **Font Awesome** | 6.0.0 | Icons Library |
| **Google Fonts** | - | Inter Font Family |

---

## 📂 Project Structure
myblogs/
│
├── app.py # Main Flask application
├── requirements.txt # Python dependencies
├── README.md # Project documentation
│
├── static/
│ └── css/
│ └── style.css # Complete stylesheet (all styles)
│
├── templates/
│ ├── base.html # Base template (header, footer, modals)
│ ├── index.html # Homepage with hero & join sections
│ ├── signup.html # User registration page
│ ├── signin.html # User login page
│ ├── dashboard.html # User dashboard with blog table
│ ├── create_blog.html # Create new blog post form
│ ├── edit_blog.html # Edit existing blog post form
│ ├── view_blog.html # Article view page with sidebar
│ ├── memories.html # Memories collection grid
│ ├── add_memory.html # Save new memory form
│ ├── edit_memory.html # Edit existing memory form
│ └── view_memory.html # Memory detail view page
│
└── instance/
└── blog.db # SQLite database (auto-generated)


---

## 📥 Installation & Setup

### Prerequisites
- **Python 3.8** or higher installed on your system
- **pip** (Python package manager)
- **Git** (optional, for cloning repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/myblogs.git
cd myblogs

### Step 2: Create Virtual Environment
windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

### Step 3: Install Dependencies
pip install -r requirements.txt

### Step 4: Run the Application
python app.py

### Step 5: Open in Browser
http://localhost:5000

📦 Dependencies
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Werkzeug==3.0.1


🎯 How to Use
1. Create Account
Click Sign Up → Enter username, email, password → Click Sign In

2. Write Blog Post
Click Create Blog → Enter title & content → Click Publish Blog

3. Manage Posts
Go to Dashboard → View / Edit / Delete your posts

4. Save Memories
Click 💭 Memories → Click ✨ Save a Memory → Fill details → Click Save

5. View Content
Click any blog title or memory to view full details on a dedicated page

6. Contact Support
Use Contact Us form in footer or email directly


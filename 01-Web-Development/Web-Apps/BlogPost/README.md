# BlogPost

A collection of blog web app iterations, progressing from static HTML/CSS/JS designs to a PHP + MySQL backend version.

## Versions Included

1. **`BlogPost - My Design/BlogPost Original/`** & **`BlogPost 2.0 - My Design/`**
   - Static frontend versions. Open `index.html` directly in a browser (or via VS Code Live Server).

2. **`Blog Post - Ai Used (php database integration)/`**
   - Dynamic version using **PHP (PDO)** and **MySQL** with file upload support.

## How to Run the PHP + MySQL Version

1. Install **XAMPP** (or any local Apache + PHP + MySQL stack).
2. Copy the `Blog Post - Ai Used (php database integration)` folder into your web root (e.g. `C:\xampp\htdocs\blogpost`).
3. Start **Apache** and **MySQL** in the XAMPP Control Panel.
4. Create an `uploads/` directory inside the project folder so uploaded images can be saved.
5. Open `http://localhost/phpmyadmin` and create the database and `posts` table:
   ```sql
   CREATE DATABASE blog;
   USE blog;

   CREATE TABLE posts (
     id INT AUTO_INCREMENT PRIMARY KEY,
     title VARCHAR(255) NOT NULL,
     description TEXT NOT NULL,
     file VARCHAR(255) DEFAULT NULL,
     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   ```
6. Verify database credentials in `index.php` (defaults to `localhost`, `dbname = blog`, `user = root`, `pass = ''`).
7. Open `http://localhost/blogpost/` in your browser.

# ChatApp (PHP + MySQL Reference)

A real-time web chat application built with PHP, MySQL, and JavaScript (saved as a third-party reference project).

## Prerequisites

- **XAMPP** (Apache + PHP + MySQL) or an equivalent local PHP/MySQL stack.

## How to Run

1. Copy this `ChatApp` folder into your XAMPP `htdocs` directory (e.g. `C:\xampp\htdocs\chatapp`).
2. Open the **XAMPP Control Panel** and start **Apache** and **MySQL**.
3. Open `http://localhost/phpmyadmin` in your browser.
4. Create a new database named `chatapp`:
   ```sql
   CREATE DATABASE chatapp;
   ```
5. Select the `chatapp` database, open the **Import** (or **SQL**) tab, and import `chatapp.sql`.
6. Check `php/config.php` to confirm the database credentials match your MySQL setup (defaults to `localhost`, `root`, empty password `""`, database `chatapp`).
7. Visit `http://localhost/chatapp` in your browser.

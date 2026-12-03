<?php
session_start();

// Database connection
$host = 'localhost';
$dbname = 'blog';
$user = 'root'; // Default XAMPP MySQL username
$pass = ''; // Default XAMPP MySQL password is empty

try {
    $pdo = new PDO("mysql:host=$host;dbname=$dbname", $user, $pass);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die("Could not connect to the database $dbname :" . $e->getMessage());
}

// Handle form submission
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $title = $_POST['title'];
    $description = $_POST['description'];
    $file = $_FILES['fileUpload'];

    // Handle file upload (optional)
    $fileName = null;
    if ($file['error'] === UPLOAD_ERR_OK) {
        $fileName = basename($file['name']);
        move_uploaded_file($file['tmp_name'], "uploads/" . $fileName); // Save file to 'uploads' directory
    }

    // Insert the blog post into the database
    $stmt = $pdo->prepare("INSERT INTO posts (title, description, file) VALUES (?, ?, ?)");
    $stmt->execute([$title, $description, $fileName]);

    // Redirect to the same page to avoid form resubmission
    header("Location: " . $_SERVER['PHP_SELF']);
    exit;
}

// Function to display blog posts
function displayPosts($pdo) {
    $stmt = $pdo->query("SELECT * FROM posts ORDER BY created_at DESC");
    while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
        echo "<h2>" . htmlspecialchars($row['title']) . "</h2>";
        echo "<p>" . nl2br(htmlspecialchars($row['description'])) . "</p>";
        if ($row['file']) {
            echo "<img src='uploads/" . htmlspecialchars($row['file']) . "' alt='Uploaded Image' />";
        }
        echo "<hr>";
    }
}


?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blog</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>Gauransh - Blog Posts</h1>
        <h4>Let 's write about something interesting!</h4>
    </header>
    <hr style="width: 100%; border-width: 5px; border-color: dimgray;">

    <main>
        <h2>Make New Blog Post</h2>
        <form action="" method="POST" enctype="multipart/form-data">
            <label for="Title">Enter Title:</label>
            <input id="Title" type="text" name="title" placeholder="Title" required>
            <label for="description">Enter Description:</label>
            <textarea name="description" placeholder="Description" required></textarea>
            <button type="submit">Post</button>
        </form>
    </main>
    <hr style="width: 100%; border-width: 5px; border-color: dimgray;">
    <main>
        <h2>Saved Blogs</h2>
        <hr>
    </main>
    <main id="blogs">
            <?php displayPosts($pdo); ?>
    </main>
</body>
</html>

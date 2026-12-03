function submitBlogPost(event) {
    event.preventDefault(); // Prevent the form from submitting the traditional way

    const title = document.getElementById('Title').value;
    const description = document.getElementById('description').value;
    const fileInput = document.getElementById('fileUpload');
    const file = fileInput.files[0]; // Get the uploaded file

    // Create a new blog post element
    const blogPost = {
        title: title,
        description: description,
        timestamp: new Date().toISOString(),
        file: file ? file.name : null
    };

    // Save the blog post to Local Storage
    saveBlogPost(blogPost);

    // Clear the form fields
    document.getElementById('Title').value = '';
    document.getElementById('description').value = '';
    fileInput.value = ''; // Reset file input
}

function saveBlogPost(blogPost) {
    // Get existing blog posts from Local Storage
    let blogPosts = JSON.parse(localStorage.getItem('blogPosts')) || [];

    // Add the new blog post to the array
    blogPosts.push(blogPost);

    // Save the updated array back to Local Storage
    localStorage.setItem('blogPosts', JSON.stringify(blogPosts));

    // Display the updated blog posts
    displayBlogPosts();
}

function displayBlogPosts() {
    const blogsContainer = document.getElementById('blogs');
    blogsContainer.innerHTML = ''; // Clear existing posts

    // Get blog posts from Local Storage
    const blogPosts = JSON.parse(localStorage.getItem('blogPosts')) || [];

    // Create HTML elements for each blog post
    blogPosts.forEach((post) => {
        const blogPostElement = document.createElement('div');
        blogPostElement.classList.add('blog-post');
        blogPostElement.innerHTML = `
            <h3>${post.title}</h3>
            <p>${post.description}</p>
            <p style="color: grey; font-size: 0.9em;">Submitted on: ${new Date(post.timestamp).toLocaleString()}</p>
        `;

        // Add file icon if a file was uploaded
        if (post.file) {
            const fileIcon = document.createElement('span');
            fileIcon.textContent = '📎';
            fileIcon.style.cursor = 'pointer';
            blogPostElement.appendChild(fileIcon);
        }

        // Create a delete icon
        const deleteIcon = document.createElement('span');
        deleteIcon.textContent = '❌'; // Cross icon
        deleteIcon.classList.add('delete-icon');
        deleteIcon.style.cursor = 'pointer';
        deleteIcon.onclick = () => {
            deleteBlogPost(post.timestamp); // Use timestamp as identifier
        };
        blogPostElement.appendChild(deleteIcon);

        blogsContainer.appendChild(blogPostElement);
    });
}

function deleteBlogPost(timestamp) {
    // Get existing blog posts from Local Storage
    let blogPosts = JSON.parse(localStorage.getItem('blogPosts')) || [];

    // Filter out the blog post to delete
    blogPosts = blogPosts.filter(post => post.timestamp !== timestamp);

    // Save the updated array back to Local Storage
    localStorage.setItem('blogPosts', JSON.stringify(blogPosts));

    // Display the updated blog posts
    displayBlogPosts();
}

// Load blog posts when the page loads
window.onload = displayBlogPosts;
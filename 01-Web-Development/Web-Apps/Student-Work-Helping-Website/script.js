const registrationForm = document.getElementById('registrationForm');
const loginForm = document.getElementById('loginForm');
const messageDiv = document.getElementById('message');

registrationForm.addEventListener('submit', function(event) {
  event.preventDefault();
  const name = document.getElementById('name').value;
  const email = document.getElementById('email').value;
  const password = document.getElementById('password').value;
  if (name && email && password) {
    messageDiv.textContent = 'Registration Successful';
    messageDiv.style.color = 'green';
  } else {
    messageDiv.textContent = 'All fields are required!';
    messageDiv.style.color = 'red';
  }
});

loginForm.addEventListener('submit', function(event) {
  event.preventDefault();
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;
  // Simulate login (replace with your authentication logic)
  if (username === 'admin' && password === 'password123') {
    messageDiv.textContent = 'Login Successful!';
    messageDiv.style.color = 'green';
  } else {
    messageDiv.textContent = 'Invalid username or password!';
    messageDiv.style.color = 'red';
  }
});

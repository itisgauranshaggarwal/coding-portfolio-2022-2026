const nameInput = document.getElementById('name');
const phoneInput = document.getElementById('phone');

nameInput.addEventListener('focus', () => {
  nameInput.placeholder = '';
});

nameInput.addEventListener('blur', () => {
  nameInput.placeholder = 'Who are you today?';
});

phoneInput.addEventListener('focus', () => {
  phoneInput.placeholder = '';
});

phoneInput.addEventListener('blur', () => {
  phoneInput.placeholder = '(###) ###-####';
});

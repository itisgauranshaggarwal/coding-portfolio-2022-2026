    const noBtn = document.getElementById('noBtn');
    const okBtn = document.getElementById('okBtn');
    const mainText = document.getElementById('mainText');
    const popup = document.getElementById('popup');

    const messages = [
      "maan jao yaar 😭",
      "itna bhi bhaav mt khao ab 🥱🙄",
      "acchi didi hai na? aise gussa nahi krte 💐",
      "Ye lo aapke liye: 🌺🪻🌷🌼🪅💐",
      "Im SO SORRYYYY",
      "Aur Lo:\n 💮🌹🎴😇🪅🎈🎈🍹",
      "Nahi manoge???",
      "Maan jao nahi to..",
      "Nahi to mai kuchh kr bhi to nahi skta 😭😭😭"
    ];
    let msgIndex = 0;

    const isTouch = 'ontouchstart' in window;

    function glideButton() {
      const randX = Math.random() * (window.innerWidth - 150);
      const randY = Math.random() * (window.innerHeight - 60);
      noBtn.style.position = 'absolute';
      noBtn.style.left = randX + 'px';
      noBtn.style.top = randY + 'px';
    }

    noBtn.addEventListener('click', () => {
      mainText.textContent = messages[msgIndex % messages.length];
      msgIndex++;
      glideButton();
    });

    if (!isTouch) {
      // Hovering the NO button changes message + glides
      noBtn.addEventListener('mouseenter', () => {
        mainText.textContent = messages[msgIndex % messages.length];
        msgIndex++;
        glideButton();
      });
    }


    okBtn.addEventListener('click', () => {
      popup.classList.add('open');
    });
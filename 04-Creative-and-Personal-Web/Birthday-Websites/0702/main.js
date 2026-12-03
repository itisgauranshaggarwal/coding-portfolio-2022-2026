let highestZ = 1;

class Paper {
  holdingPaper = false;
  rotation = Math.random() * 30 - 15;
  currentPaperX = 0;
  currentPaperY = 0;
  velX = 0;
  velY = 0;
  prevX = 0;
  prevY = 0;
  startX = 0;
  startY = 0;
  moveX = 0;
  moveY = 0;
  momentumActive = false;
  friction = 0.92; // how quickly momentum slows down

  init(paper) {
    const updateTransform = () => {
      paper.style.transform = `translateX(${this.currentPaperX}px) translateY(${this.currentPaperY}px) rotateZ(${this.rotation}deg)`;
    };

    // Move logic shared by mouse + touch
    const moveHandler = (clientX, clientY) => {
      if (!this.holdingPaper) return;

      this.moveX = clientX;
      this.moveY = clientY;
      this.velX = this.moveX - this.prevX;
      this.velY = this.moveY - this.prevY;

      // subtle auto-rotation based on horizontal velocity
      this.rotation += this.velX * 0.2;

      this.currentPaperX += this.velX;
      this.currentPaperY += this.velY;

      this.prevX = this.moveX;
      this.prevY = this.moveY;

      updateTransform();
    };

    // --- TOUCH EVENTS ---
    paper.addEventListener('touchstart', (e) => {
      if (this.holdingPaper) return;
      this.holdingPaper = true;
      this.momentumActive = false;
      paper.style.zIndex = highestZ++;

      const touch = e.touches[0];
      this.startX = touch.clientX;
      this.startY = touch.clientY;
      this.prevX = this.startX;
      this.prevY = this.startY;
    });

    paper.addEventListener('touchmove', (e) => {
      e.preventDefault();
      const touch = e.touches[0];
      moveHandler(touch.clientX, touch.clientY);
    });

    paper.addEventListener('touchend', () => {
      this.holdingPaper = false;
      this.startMomentum(updateTransform);
    });

    // --- MOUSE EVENTS ---
    paper.addEventListener('mousedown', (e) => {
      if (this.holdingPaper) return;
      this.holdingPaper = true;
      this.momentumActive = false;
      paper.style.zIndex = highestZ++;
      this.startX = e.clientX;
      this.startY = e.clientY;
      this.prevX = this.startX;
      this.prevY = this.startY;
    });

    document.addEventListener('mousemove', (e) => {
      moveHandler(e.clientX, e.clientY);
    });

    window.addEventListener('mouseup', () => {
      if (this.holdingPaper) {
        this.holdingPaper = false;
        this.startMomentum(updateTransform);
      }
    });

    // prevent accidental text selection
    paper.addEventListener('contextmenu', (e) => e.preventDefault());
  }

  // --- MOMENTUM EFFECT ---
  startMomentum(updateTransform) {
    if (this.momentumActive) return;
    this.momentumActive = true;

    const animate = () => {
      if (this.holdingPaper) return; // stop if user grabs again

      this.currentPaperX += this.velX;
      this.currentPaperY += this.velY;
      this.rotation += this.velX * 0.2; // natural continued spin

      this.velX *= this.friction;
      this.velY *= this.friction;

      updateTransform();

      // stop when velocity is very low
      if (Math.abs(this.velX) > 0.5 || Math.abs(this.velY) > 0.5) {
        requestAnimationFrame(animate);
      } else {
        this.momentumActive = false;
      }
    };

    requestAnimationFrame(animate);
  }
}

// --- INIT ALL PAPERS ---
const papers = Array.from(document.querySelectorAll('.paper'));
papers.forEach(paper => {
  const p = new Paper();
  p.init(paper);
});

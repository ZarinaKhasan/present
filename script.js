const slides = document.querySelectorAll('.slide');
let current = 0;

function scrollToSlide(idx) {
  if (idx < 0 || idx >= slides.length) return;
  current = idx;
  slides[idx].scrollIntoView({ behavior: 'smooth', block: 'start' });
}

document.addEventListener('keydown', function(e) {
  if (e.key === ' ' || e.key === 'ArrowRight' || e.key === 'ArrowDown') {
    e.preventDefault();
    scrollToSlide(current + 1);
  } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
    e.preventDefault();
    scrollToSlide(current - 1);
  } else if (e.key === 'f' || e.key === 'F') {
    toggleFullscreen();
  }
});

function toggleFullscreen() {
  if (!document.fullscreenElement) {
    document.documentElement.requestFullscreen();
  } else {
    document.exitFullscreen();
  }
}

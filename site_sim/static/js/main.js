// PyPI Mock - Main JS
document.addEventListener('DOMContentLoaded', function() {
  // Keyboard shortcut: '/' focuses search
  document.addEventListener('keydown', function(e) {
    if (e.key === '/' && !e.target.matches('input, textarea')) {
      e.preventDefault();
      var search = document.querySelector('.site-header__search input') || document.querySelector('.hero__search input');
      if (search) search.focus();
    }
  });
});

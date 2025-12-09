// Theme Toggle
document.addEventListener('DOMContentLoaded', function() {
    // Theme toggle functionality
    const themeToggle = document.getElementById('themeToggle');
    const themeIcon = document.getElementById('themeIcon');
    const html = document.documentElement;
    
    // Check for saved theme preference or use system preference
    const savedTheme = localStorage.getItem('theme') || 
                      (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    
    // Apply the saved theme
    if (savedTheme === 'dark') {
        html.setAttribute('data-bs-theme', 'dark');
        if (themeToggle) themeToggle.checked = true;
        if (themeIcon) themeIcon.className = 'bi bi-sun-fill';
    } else {
        html.setAttribute('data-bs-theme', 'light');
        if (themeToggle) themeToggle.checked = false;
        if (themeIcon) themeIcon.className = 'bi bi-moon-fill';
    }
    
    // Toggle theme when switch is clicked
    if (themeToggle) {
        themeToggle.addEventListener('change', function() {
            if (this.checked) {
                html.setAttribute('data-bs-theme', 'dark');
                if (themeIcon) themeIcon.className = 'bi bi-sun-fill';
                localStorage.setItem('theme', 'dark');

// Modal Functions
function showTerms() {
    document.getElementById('termsModal').classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeTerms() {
    document.getElementById('termsModal').classList.remove('active');
    document.body.style.overflow = 'auto';
    document.getElementById('agreeTerms').checked = false;
    document.getElementById('agreeLegal').checked = false;
    document.getElementById('agreeResponsibility').checked = false;
    updateAcceptButton();
}

function updateAcceptButton() {
    const allChecked = 
        document.getElementById('agreeTerms').checked &&
        document.getElementById('agreeLegal').checked &&
        document.getElementById('agreeResponsibility').checked;
    
    document.getElementById('acceptButton').disabled = !allChecked;
}

function downloadTool() {
    const githubUrl = 'https://github.com/HappySR/Scrape-Master';
    
    // Track conversion (if you add analytics later)
    if (typeof gtag !== 'undefined') {
        gtag('event', 'download_click', {
            'event_category': 'engagement',
            'event_label': 'GitHub Redirect'
        });
    }
    
    window.open(githubUrl, '_blank');
    closeTerms();
}

// Checkbox event listeners
document.getElementById('agreeTerms').addEventListener('change', updateAcceptButton);
document.getElementById('agreeLegal').addEventListener('change', updateAcceptButton);
document.getElementById('agreeResponsibility').addEventListener('change', updateAcceptButton);

// Scroll animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, observerOptions);

document.addEventListener('DOMContentLoaded', () => {
    const fadeElements = document.querySelectorAll('.fade-in');
    fadeElements.forEach(el => observer.observe(el));
});

// Close modal on Escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && document.getElementById('termsModal').classList.contains('active')) {
        closeTerms();
    }
});

// Close modal on outside click
document.getElementById('termsModal').addEventListener('click', (e) => {
    if (e.target === document.getElementById('termsModal')) {
        closeTerms();
    }
});

// Mobile menu toggle
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        navMenu.classList.toggle('active');
        hamburger.classList.toggle('active');
    });
}

// Close menu when clicking on a link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
        if (hamburger) hamburger.classList.remove('active');
    });
});

// Dropdown toggle for mobile
document.querySelectorAll('.dropdown-toggle').forEach(toggle => {
    toggle.addEventListener('click', (e) => {
        if (window.innerWidth <= 768) {
            e.preventDefault();
            const dropdown = toggle.closest('.dropdown');
            dropdown.classList.toggle('active');
        }
    });
});

// Language translations
const translations = {
    en: {
        'home': 'Home',
        'about-us': 'About Us',
        'who-we-are': 'Who We Are',
        'ceo-message': "CEO's Message",
        'business-methodology': 'Business Methodology',
        'products': 'Products',
        'our-services': 'Our Services',
        'some-projects': 'Some of our projects',
        'partners': 'Partners',
        'our-partners': 'Our Partners',
        'partnership-benefits': 'Partnership Benefits',
        'welcome': 'Welcome to Right Tec',
        'leading-medical': 'Leading Medical Solutions Provider',
        'delivering-excellence': 'Delivering excellence in healthcare products and services',
        'explore-products': 'Explore Our Products',
        'why-choose': 'Why Choose Right Tec?',
        'quick-nav': 'Quick Navigation',
        'footer-text': 'Right Tec Company. All rights reserved.'
    },
    ar: {
        'home': 'الرئيسية',
        'about-us': 'من نحن',
        'who-we-are': 'من نحن',
        'ceo-message': 'رسالة الرئيس التنفيذي',
        'business-methodology': 'منهجية العمل',
        'products': 'المنتجات',
        'our-services': 'خدماتنا',
        'some-projects': 'بعض مشاريعنا',
        'partners': 'الشركاء',
        'our-partners': 'شركاؤنا',
        'partnership-benefits': 'فوائد الشراكة',
        'welcome': 'مرحبا بك في Right Tec',
        'leading-medical': 'مزود حلول طبية رائدة',
        'delivering-excellence': 'تقديم التميز في منتجات وخدمات الرعاية الصحية',
        'explore-products': 'استكشف منتجاتنا',
        'why-choose': 'لماذا تختار Right Tec؟',
        'quick-nav': 'التنقل السريع',
        'footer-text': 'شركة Right Tec. جميع الحقوق محفوظة.'
    }
};

let currentLang = 'en';

// Language toggle
const langToggle = document.getElementById('lang-toggle');
if (langToggle) {
    langToggle.addEventListener('click', () => {
        currentLang = currentLang === 'en' ? 'ar' : 'en';
        updateLanguage();
        document.documentElement.lang = currentLang;
        document.documentElement.dir = currentLang === 'ar' ? 'rtl' : 'ltr';
        localStorage.setItem('language', currentLang);
    });
}

function updateLanguage() {
    const elements = document.querySelectorAll('[data-i18n]');
    elements.forEach(el => {
        const key = el.getAttribute('data-i18n');
        if (translations[currentLang][key]) {
            el.textContent = translations[currentLang][key];
        }
    });
    
    if (langToggle) {
        langToggle.innerHTML = currentLang === 'en' ? '<i class="fas fa-globe"></i> العربية' : '<i class="fas fa-globe"></i> English';
    }
}

// Load saved language preference
window.addEventListener('DOMContentLoaded', () => {
    const savedLang = localStorage.getItem('language') || 'en';
    currentLang = savedLang;
    document.documentElement.lang = currentLang;
    document.documentElement.dir = currentLang === 'ar' ? 'rtl' : 'ltr';
    updateLanguage();
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

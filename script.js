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

    // Make selected images clickable to WhatsApp + add hover effects
    const WHATSAPP_NUMBER = '967775012345';
    const whatsappUrl = `https://wa.me/${WHATSAPP_NUMBER}`;

    const clickableImageBaseNames = new Set([
        '05','005','4','04','004','3','03','003','02','002','01','001','09','009',
        '8','08','008','7','07','007','6','06','006','5',
        '888','777','666','555','444','333','222','111',
        '013','012','011','010','a','1313','1212','1111','1010','999',
        'clinical-accessories-supplies','dental-lab','1','orthopedic-and-rehabilitation-care1',
        'neww','s','q','z'
    ]);

    function getBaseNameFromUrl(url) {
        try {
            const withoutQuery = String(url || '').split('?')[0].split('#')[0];
            const last = withoutQuery.split('/').pop() || '';
            const base = last.includes('.') ? last.slice(0, last.lastIndexOf('.')) : last;
            return base.trim().toLowerCase();
        } catch (_) {
            return '';
        }
    }

    function shouldAttachWhatsApp(baseName) {
        if (!baseName) return false;

        // Exact match (e.g. 001)
        if (clickableImageBaseNames.has(baseName)) return true;

        // Media uploads sometimes become: 004_xxxxx or 5_xxxxx
        const prefix = baseName.split('_')[0];
        if (prefix && clickableImageBaseNames.has(prefix)) return true;

        // Extra safety: allow startsWith for cases like "Dental-Lab (1)" => "dental-lab (1)"
        for (const key of clickableImageBaseNames) {
            if (baseName.startsWith(key)) return true;
        }
        return false;
    }

    document.querySelectorAll('img').forEach(img => {
        const base = getBaseNameFromUrl(img.getAttribute('src') || '');
        if (!base) return;

        if (shouldAttachWhatsApp(base)) {
            img.classList.add('wa-clickable-image');
            img.style.cursor = 'pointer';

            img.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation();
                window.open(whatsappUrl, '_blank', 'noopener,noreferrer');
            });
        }
    });

    // Projects accordion (Some of our projects)
    function toggleProjectSection(container, header) {
        const content = container.querySelector('[data-project-content]');
        const isOpen = container.classList.toggle('is-open');
        if (header) header.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
        if (content) {
            content.style.display = isOpen ? '' : 'none';
        }
    }

    document.querySelectorAll('[data-project-accordion]').forEach(container => {
        const header = container.querySelector('[data-project-toggle]');
        if (!header) return;

        // Ensure collapsed by default
        const content = container.querySelector('[data-project-content]');
        if (content && header.getAttribute('aria-expanded') !== 'true') {
            content.style.display = 'none';
        }

        header.addEventListener('click', () => toggleProjectSection(container, header));
        header.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                toggleProjectSection(container, header);
            }
        });
    });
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

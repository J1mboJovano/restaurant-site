document.addEventListener("DOMContentLoaded", () => {
    
    // 1. Зміна фону навігації при скролі
    const navbar = document.querySelector('.navbar');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // 2. Анімація елементів при появі на екрані (Intersection Observer)
    const observerOptions = {
        threshold: 0.15, // Спрацьовує, коли видно 15% елемента
        rootMargin: "0px 0px -50px 0px"
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target); // Анімація програється лише один раз
            }
        });
    }, observerOptions);

    // Знаходимо всі елементи з класом .scroll-reveal
    const scrollElements = document.querySelectorAll('.scroll-reveal');
    scrollElements.forEach(el => observer.observe(el));

    // 3. Плавний скрол для якорів (на випадок старих браузерів)
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            
            if (targetElement){
                window.scrollTo({
                    top: targetElement.offsetTop - 80, // Відступ для фіксованого хедера
                    behavior: 'smooth'
                });
            }
        });
    });
});
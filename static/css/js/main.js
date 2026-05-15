// === Панель доступности (ГОСТ Р 52872-2012) ===

function toggleAccessible() {
    var controls = document.getElementById('a11yControls');
    controls.hidden = !controls.hidden;
    document.body.classList.toggle('a11y-on');
    localStorage.setItem('a11y', document.body.classList.contains('a11y-on') ? '1' : '0');
}

function setFont(size) {
    document.body.classList.remove('font-large', 'font-xlarge');
    if (size === 'large') document.body.classList.add('font-large');
    if (size === 'xlarge') document.body.classList.add('font-xlarge');
    localStorage.setItem('a11y-font', size);
}

function setScheme(scheme) {
    document.body.classList.remove('scheme-bw', 'scheme-wb', 'scheme-beige');
    document.body.classList.add('scheme-' + scheme);
    localStorage.setItem('a11y-scheme', scheme);
}

function toggleImages() {
    document.body.classList.toggle('no-images');
    localStorage.setItem('a11y-noimg', document.body.classList.contains('no-images') ? '1' : '0');
}

function resetA11y() {
    document.body.className = 'theme-default';
    ['a11y', 'a11y-font', 'a11y-scheme', 'a11y-noimg'].forEach(function(key) {
        localStorage.removeItem(key);
    });
    document.getElementById('a11yControls').hidden = true;
}

// Восстановление настроек при загрузке страницы
(function() {
    if (localStorage.getItem('a11y') === '1') {
        document.body.classList.add('a11y-on');
        document.getElementById('a11yControls').hidden = false;
    }
    var font = localStorage.getItem('a11y-font');
    if (font && font !== 'normal') setFont(font);
    var scheme = localStorage.getItem('a11y-scheme');
    if (scheme) setScheme(scheme);
    if (localStorage.getItem('a11y-noimg') === '1') {
        document.body.classList.add('no-images');
    }
})();
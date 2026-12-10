
const navigation = {
    currentSection: 0,
    sections: [],
    sectionElements: [],
    dots: [],
    scrollUp: null,
    scrollDown: null,
    sectionNetOrdersOverlay: false,
    netOrdersUpdated: false
};

function hex_to_rgba(hexColor, alpha) {
    hexColor = hexColor.replace(/^#/, '');

    const r = parseInt(hexColor.slice(0, 2), 16);
    const g = parseInt(hexColor.slice(2, 4), 16);
    const b = parseInt(hexColor.slice(4, 6), 16);

    return `RGBA(${r},${g},${b},${alpha})`;
}

function fadeInNetOrdersOverlay(graph, duration=100, steps=5) {
    const interval = duration / steps;

    let step = 0;
    const fade = setInterval(() => {
        step++;
        const opacity = (step / steps) * 1;
        window.Plotly.relayout(graph, {
            'shapes[0].opacity': opacity
        });

        if (step >= steps) {
            clearInterval(fade);
        }

    }, interval);
}

function fadeOutNetOrdersOverlay(graph, duration=100, steps=5) {
    const interval = duration / steps;

    let step = 0;
    const fade = setInterval(() => {
        step++;
        const opacity = 1 * (1 - step / steps);
        window.Plotly.relayout(graph, {
            'shapes[0].opacity': opacity,
            'annotations[0].opacity': 0
        });

        if (step >= steps) {
            clearInterval(fade);
            window.Plotly.relayout(graph, {
                'shapes': [],
                'xaxis.autorange': true,
                'title.text': 'Monthly Net Orders: Airbus vs Boeing'
            });
        }
    }, interval);
}

function hideInfobox() {
    document.getElementById('net-order-info').style.display = "none";
    return;
}

function updateFocus() {
    const section = navigation.sectionElements[navigation.currentSection];

    if (!section) return;

    if (section.id === "section_plane") {
        const iframe = document.getElementById("plane_frame");

        if (iframe) {
            iframe.tabIndex = -1;
            iframe.focus();
        }

        return;
    }
}


function updateNavigation() {
    navigation.dots.forEach((dot, i) => {
        dot.classList.toggle(
            "active",
            i === navigation.currentSection
        );
    });

    navigation.scrollUp.disabled = navigation.currentSection === 0;
    navigation.scrollDown.disabled = navigation.currentSection === navigation.sections.length - 1;

    updateFocus();
}

function scrollToSection(index) {
    const { sections } = navigation;

    navigation.currentSection = Math.max(0, Math.min(index, sections.length - 1));

    sections[navigation.currentSection].scrollIntoView({
        behavior: "smooth",
        block: "start"
    });

    updateNavigation();
}


function scrollToNextSection() {
    scrollToSection(navigation.currentSection + 1);
}


function scrollToPreviousSection() {
    if (navigation.sections[navigation.currentSection].id === 'section_net_orders') {
        if (navigation.sectionNetOrdersOverlay) {
            navigation.sectionNetOrdersOverlay = false;
            navigation.netOrdersUpdated = false;

            const graphContainer = document.getElementById('Net_Order');
            const graph = graphContainer?.querySelector('.js-plotly-plot');
            if (graph && graph._fullLayout) {
                fadeOutNetOrdersOverlay(graph);
            }

            updateFocus();
            return;
        }
    }

    scrollToSection(navigation.currentSection - 1);
}


function initializeScrollNavigation() {
    const sections = document.querySelectorAll(".section");
    const dotsContainer = document.getElementById("scroll-dots");
    const scrollUp = document.getElementById("scroll-up");
    const scrollDown = document.getElementById("scroll-down");

    // Wait for Dash to render components
    if (!sections.length || !dotsContainer || !scrollUp || !scrollDown) {
        return false;
    }

    // Prevent duplicate initialization
    if (dotsContainer.dataset.initialized === "true") {
        return true;
    }

    dotsContainer.dataset.initialized = "true";

    // Initialize shared state
    navigation.sections = Array.from(sections);
    navigation.sectionElements = document.querySelectorAll('[id^="section_"]');
    navigation.scrollUp = scrollUp;
    navigation.scrollDown = scrollDown;
    navigation.currentSection = 0;
    navigation.dots = [];

    // Create navigation dots
    navigation.sections.forEach((_, i) => {
        const dot = document.createElement("button");

        dot.className = "scroll-dot";
        dot.addEventListener("click", () => scrollToSection(i));

        dotsContainer.appendChild(dot);
        navigation.dots.push(dot);
    });

    // Navigation arrows
    scrollUp.addEventListener("click", scrollToPreviousSection);
    scrollDown.addEventListener("click", scrollToNextSection);

    // Keyboard navigation
    document.addEventListener("keydown", (e) => {
        if (e.key === "ArrowUp") {
            e.preventDefault();
            scrollToPreviousSection();
        }

        if (e.key === "ArrowDown") {
            e.preventDefault();
            scrollToNextSection();
        }
    });

    // Scroll navigation
    document.addEventListener("wheel", (e) => {
        if (e.deltaY < 0) {
            scrollToPreviousSection();
        } else {
            scrollToNextSection();
        }
    });

    // Track visible sections
    const observer = new IntersectionObserver(entries => {
        entries.forEach(({ target, isIntersecting, intersectionRatio }) => {
            if (!isIntersecting || intersectionRatio < 0.6) return;

            const index = navigation.sections.indexOf(target);

            if (index !== -1 && index !== navigation.currentSection) {
                navigation.currentSection = index;
                updateNavigation();
            }
        });
    }, {
        threshold: [0.6]
    });

    navigation.sections.forEach(section => observer.observe(section));

    updateNavigation();

    return true;
}


window.scrollToNextSection = scrollToNextSection;
window.scrollToPreviousSection = scrollToPreviousSection;
window.scrollToSection = scrollToSection;


if (!initializeScrollNavigation()) {
    const mutationObserver = new MutationObserver(() => {
        if (initializeScrollNavigation()) {
            mutationObserver.disconnect();
        }
    });

    mutationObserver.observe(document.body, {
        childList: true,
        subtree: true
    });
}
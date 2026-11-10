
(function () {
    function initializeScrollNavigation() {
        const sections = document.querySelectorAll(".section");
        const dotsContainer = document.getElementById("scroll-dots");
        const scrollUp = document.getElementById("scroll-up");
        const scrollDown = document.getElementById("scroll-down");

        // Wait until Dash has rendered everything
        if (!sections.length || !dotsContainer || !scrollUp || !scrollDown) {
            return false;
        }

        // Prevent duplicate initialization
        if (dotsContainer.dataset.initialized === "true") {
            return true;
        }

        dotsContainer.dataset.initialized = "true";
        let currentSection = 0;

        // Generate navigation dots
        sections.forEach((_, index) => {
            const dot = document.createElement("button");

            dot.className = "scroll-dot";
            dot.addEventListener("click", function () {
                scrollToSection(index);
            });

            dotsContainer.appendChild(dot);

        });

        const dots = dotsContainer.querySelectorAll(".scroll-dot");

        // Scroll to a specific section
        function scrollToSection(index) {
            index = Math.max(0, Math.min(index, sections.length - 1));
            currentSection = index;
            sections[index].scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

            updateNavigation();
        }

        // Update navigation appearance
        function updateNavigation() {
            dots.forEach((dot, index) => {
                dot.classList.toggle("active", index === currentSection);
            });
            scrollUp.disabled = currentSection === 0;
            scrollDown.disabled = currentSection === sections.length - 1;
        }

        // Up arrow
        scrollUp.addEventListener("click", function () {
            scrollToSection(currentSection - 1);
        });

        // Down arrow
        scrollDown.addEventListener("click", function () {
            scrollToSection(currentSection + 1);
        });

        // Detect which section is currently visible
        const observer = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const index = Array.from(sections).indexOf(entry.target);
                    currentSection = index;
                    updateNavigation();
                }
            });
        }, {
            threshold: 0.6
        });

        sections.forEach(section => observer.observe(section));
        updateNavigation();

        return true;
    }

    // Try immediately
    if (initializeScrollNavigation()) return;

    // Watch for Dash rendering its components
    const mutationObserver = new MutationObserver(() => {
        if (initializeScrollNavigation()) {
            mutationObserver.disconnect();
        }
    });

    mutationObserver.observe(document.body, {
        childList: true,
        subtree: true
    });

})();

// Universal Sidebar Script
document.addEventListener("DOMContentLoaded", function () {
    const body = document.body;
    const toggleBtn = document.getElementById("toggle_btn");
    const mobileBtn = document.getElementById("mobile_btn");
    const sidebar = document.getElementById("sidebar");

    // Add overlay for mobile if it doesn't exist
    let sidebarOverlay = document.querySelector(".sidebar-overlay");
    if (!sidebarOverlay) {
        sidebarOverlay = document.createElement("div");
        sidebarOverlay.className = "sidebar-overlay";
        document.body.appendChild(sidebarOverlay);
    }

    // Desktop: Toggle mini-sidebar
    if (toggleBtn) {
        toggleBtn.addEventListener("click", function () {
            body.classList.toggle("mini-sidebar");
        });
    }

    // Mobile: Toggle sidebar visibility
    if (mobileBtn) {
        mobileBtn.addEventListener("click", function () {
            body.classList.toggle("slide-nav");
            sidebarOverlay.classList.toggle("opened");
            body.classList.toggle("menu-opened");
        });
    }

    // Click on overlay closes mobile sidebar
    sidebarOverlay.addEventListener("click", function () {
        body.classList.remove("slide-nav");
        sidebarOverlay.classList.remove("opened");
        body.classList.remove("menu-opened");
    });

    // Submenu toggle (works for any page)
    const submenuLinks = document.querySelectorAll("#sidebar-menu li a");
    submenuLinks.forEach(link => {
        const nextUl = link.nextElementSibling;
        if (nextUl && nextUl.tagName === "UL") {
            link.addEventListener("click", function (e) {
                e.preventDefault();
                const parentLi = this.parentElement;

                // Close other open submenus at the same level
                const openSiblings = parentLi.parentElement.querySelectorAll("li.open");
                openSiblings.forEach(sib => {
                    if (sib !== parentLi) {
                        sib.classList.remove("open");
                        const sibUl = sib.querySelector("ul");
                        if (sibUl) sibUl.style.display = "none";
                    }
                });

                // Toggle current submenu
                if (parentLi.classList.contains("open")) {
                    parentLi.classList.remove("open");
                    nextUl.style.display = "none";
                } else {
                    parentLi.classList.add("open");
                    nextUl.style.display = "block";
                }
            });
        }
    });

    // Highlight active menu item based on URL
    const currentPath = window.location.pathname;
    document.querySelectorAll("#sidebar-menu li a").forEach(link => {
        if (link.getAttribute("href") === currentPath) {
            link.classList.add("active");
            let parent = link.closest("li");
            while (parent && parent.id !== "sidebar-menu") {
                if (parent.tagName === "LI") parent.classList.add("open");
                parent = parent.parentElement;
            }
        }
    });
});

function changeLanguage(lang) {
    // current path: "/", "/contact/", "/संपर्क/"
    const currentPath = window.location.pathname;

    // send both language + current path to backend
    window.location.href =
        `/switch-language/?lang=${lang}&path=${encodeURIComponent(currentPath)}`;
}

function goToContact() {
    const host = window.location.hostname;

    if (host === "xn--11bx2e6a3b") {
        // Hindi domain
        window.location.href = window.location.origin + "/संपर्क/";
    } else {
        // English domain
        window.location.href = window.location.origin + "/contact/";
    }
}

function goToHome() {
    window.location.href = window.location.origin + "/";
}

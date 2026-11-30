const menuButton = document.querySelector(".menu-toggle");
const navigation = document.querySelector(".nav");

if (menuButton && navigation) {
    menuButton.addEventListener("click", function () {
        navigation.classList.toggle("show");
        const isOpen = navigation.classList.contains("show");
        menuButton.setAttribute("aria-expanded", isOpen);

    });

    const navLinks = navigation.querySelectorAll("a");
    navLinks.forEach(function (link) {
        link.addEventListener("click", function () {
            navigation.classList.remove("show");
            menuButton.setAttribute("aria-expanded", "false");
        });

    });

}

console.log("WanderWay Website Connected Successfully!");
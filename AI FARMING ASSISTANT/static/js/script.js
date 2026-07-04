// AI Farming Assistant JavaScript

// Welcome Message
window.onload = function () {
    console.log("AI Farming Assistant Loaded Successfully");
};

// Confirm before submitting forms
document.addEventListener("DOMContentLoaded", function () {

    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function () {

            alert("Your request is being processed...");

        });

    });

});

// Smooth scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if (target) {

            target.scrollIntoView({
                behavior: "smooth"
            });

        }

    });

});

// Button Hover Animation
const buttons = document.querySelectorAll(".btn");

buttons.forEach(button => {

    button.addEventListener("mouseover", function () {

        this.style.transform = "scale(1.05)";

    });

    button.addEventListener("mouseout", function () {

        this.style.transform = "scale(1)";

    });

});

// Footer Year (Optional)
const footer = document.querySelector("footer p");

if (footer) {

    const year = new Date().getFullYear();

    footer.innerHTML = `© ${year} AI Farming Assistant | Final Year Project`;

}